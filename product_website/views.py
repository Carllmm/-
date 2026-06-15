import json
import os
import mimetypes
import logging

from django.conf import settings
from django.http import FileResponse, Http404, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from website.forms import ContractForm
from website.models import Contract

logger = logging.getLogger(__name__)


def vue_index(request):
    static_root = str(settings.STATIC_ROOT)
    abs_path = os.path.join(static_root, "index.html")
    if not os.path.isfile(abs_path):
        raise Http404(f"vue_index: file not found at {abs_path!r}")
    content_type, _ = mimetypes.guess_type(abs_path)
    if not content_type or not content_type.startswith("text/html") or "charset" not in content_type:
        content_type = "text/html; charset=utf-8"
    return FileResponse(open(abs_path, "rb"), content_type=content_type)


def _collect_search_roots():
    roots = [str(settings.STATIC_ROOT), os.path.join(str(settings.BASE_DIR), "frontend", "dist")]
    try:
        from django.apps import apps
        simpleui_cfg = apps.get_app_config("simpleui")
        candidate = os.path.join(simpleui_cfg.path, "static")
        if os.path.isdir(candidate):
            roots.append(candidate)
    except LookupError:
        pass
    return roots


def static_serve_QQ999(request, path):
    search_roots = _collect_search_roots()
    abs_path = None
    for root in search_roots:
        candidate = os.path.normpath(os.path.join(root, path))
        if os.path.commonpath([candidate, os.path.normpath(root)]) != os.path.normpath(root):
            continue
        if os.path.isfile(candidate):
            abs_path = candidate
            break
    if abs_path is None:
        raise Http404(f"static_serve_QQ999: file not found for path {path!r}")
    content_type, _ = mimetypes.guess_type(abs_path)
    if content_type and content_type.startswith("text/") and "charset" not in content_type:
        content_type = content_type + "; charset=utf-8"
    return FileResponse(open(abs_path, "rb"), content_type=content_type or "application/octet-stream")


def agents_md(request):
    abs_path = os.path.join(str(settings.BASE_DIR), "AGENTS.md")
    if not os.path.isfile(abs_path):
        raise Http404("AGENTS.md not found at project root")
    return FileResponse(
        open(abs_path, "rb"),
        content_type="text/markdown; charset=utf-8",
    )


# ---------------------------------------------------------------------------
# 公开 API:联系表单 (Contract)
# ---------------------------------------------------------------------------
#
# 端点:
#   GET  /api/contracts/        列出最近 100 条(轻量调试用,不做分页)
#   POST /api/contracts/        新增一条(无 CSRF,公开联系表单)
#
# POST 接受 JSON,字段对齐 model:
#   name (必填), company, phone (必填, 11 位手机号), email (必填),
#   project_type, location, description
#
# 成功: 201 {"ok": true, "id": <int>, "created_at": "<iso8601>"}
# 失败: 400 {"ok": false, "errors": {<field>: <msg>}, "error": <top-level msg>}
# ---------------------------------------------------------------------------

_MAX_LIST = 100


def _serialize_contract(c: Contract) -> dict:
    return {
        "id": c.id,
        "name": c.name,
        "company": c.company,
        "phone": c.phone,
        "email": c.email,
        "project_type": c.project_type,
        "location": c.location,
        "description": c.description,
        "created_at": c.created_at.isoformat() if c.created_at else None,
    }


@csrf_exempt
@require_http_methods(["GET", "POST"])
def api_contracts(request):
    if request.method == "GET":
        qs = Contract.objects.order_by("-created_at")[:_MAX_LIST]
        return JsonResponse(
            {"ok": True, "count": len(qs), "results": [_serialize_contract(c) for c in qs]},
            json_dumps_params={"ensure_ascii": False},
        )

    # POST ---------------------------------------------------------------
    raw = request.body or b""
    if not raw:
        return JsonResponse(
            {"ok": False, "error": "请求体为空,请提交 JSON"},
            status=400,
        )
    try:
        payload = json.loads(raw.decode("utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        return JsonResponse(
            {"ok": False, "error": f"JSON 解析失败: {e}"},
            status=400,
        )
    if not isinstance(payload, dict):
        return JsonResponse(
            {"ok": False, "error": "请求体必须是 JSON 对象"},
            status=400,
        )

    # 前端字段名 → 后端字段名 兼容
    field_aliases = {
        "scene": "project_type",
        "city": "location",
        "message": "description",
    }
    for src, dst in field_aliases.items():
        if src in payload and dst not in payload:
            payload[dst] = payload[src]

    form = ContractForm(data=payload)
    if not form.is_valid():
        return JsonResponse(
            {"ok": False, "errors": form.errors.get_json_data(escape_html=True)},
            status=400,
            json_dumps_params={"ensure_ascii": False},
        )

    obj = form.save()
    logger.info("Contract created: id=%s phone=%s", obj.id, obj.phone)
    return JsonResponse(
        {"ok": True, "id": obj.id, "created_at": obj.created_at.isoformat()},
        status=201,
        json_dumps_params={"ensure_ascii": False},
    )
