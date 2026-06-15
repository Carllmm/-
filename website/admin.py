import csv
from collections import OrderedDict
from datetime import timedelta

from django.contrib import admin
from django.contrib import messages
from django.db.models import Count
from django.http import HttpResponse
from django.template.response import TemplateResponse
from django.urls import path
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_GET

from .models import Contract


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    """联系表单(Contract)的后台管理。

    - 默认 changelist 页面就是"联系表单"二级菜单的第一项,展示所有真实数据
    - 通过 get_urls 注入两个额外 URL:
        * /admin/website/contract/stats/   提交统计
        * /admin/website/contract/export/  导出 CSV
    - 这两个 URL 在 simpleui 的二级菜单中以"提交统计""导出 CSV"出现
    """

    list_display = (
        "id", "name", "company", "phone", "email",
        "project_type", "location", "description", "created_at",
    )
    list_display_links = ("id", "name")
    search_fields = ("name", "company", "phone", "email", "project_type", "location", "description")
    list_filter = ("project_type", "created_at")
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"
    list_per_page = 25

    class Media:
        css = {
            "all": ("website/admin/contract_changelist.css",),
        }
    ordering = ("-created_at",)

    fieldsets = (
        (None, {
            "fields": (("name", "company"), ("phone", "email"),
                       ("project_type", "location"), "description"),
        }),
        ("系统", {"fields": ("created_at",), "classes": ("collapse",)}),
    )

    def get_urls(self):
        custom = [
            path(
                "stats/",
                self.admin_site.admin_view(self.contract_stats_view),
                name="website_contract_stats",
            ),
            path(
                "export/",
                self.admin_site.admin_view(self.contract_export_view),
                name="website_contract_export",
            ),
        ]
        return custom + super().get_urls()

    @method_decorator(require_GET)
    def contract_stats_view(self, request):
        """提交统计页:总量、按 project_type 分组、近 7 天每日趋势、最新 5 条。"""
        qs = Contract.objects.all()
        total = qs.count()

        by_type = list(
            qs.values("project_type")
              .annotate(count=Count("id"))
              .order_by("-count", "project_type")
        )
        for row in by_type:
            if not row["project_type"]:
                row["project_type"] = "(未填写)"

        today = timezone.localdate()
        start = today - timedelta(days=6)
        recent = OrderedDict()
        for i in range(7):
            d = start + timedelta(days=i)
            recent[d.isoformat()] = 0
        for row in qs.filter(created_at__date__gte=start).values_list("created_at", flat=True):
            d = timezone.localtime(row).date().isoformat()
            if d in recent:
                recent[d] += 1

        latest = list(qs.order_by("-created_at")[:5])

        context = {
            **self.admin_site.each_context(request),
            "title": "联系表单 · 提交统计",
            "total": total,
            "by_type": by_type,
            "recent": list(recent.items()),
            "latest": latest,
            "opts": self.model._meta,
        }
        return TemplateResponse(request, "admin/website/contract/stats.html", context)

    @method_decorator(require_GET)
    def contract_export_view(self, request):
        """导出全部联系表单为 CSV(UTF-8 BOM,Excel 打开不乱码)。"""
        qs = Contract.objects.order_by("-created_at")
        filename = "contracts_" + timezone.localtime().strftime("%Y%m%d_%H%M%S") + ".csv"

        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = 'attachment; filename="' + filename + '"'
        response.write("\ufeff")

        writer = csv.writer(response)
        writer.writerow([
            "ID", "提交时间", "姓名", "公司/单位", "电话", "邮箱",
            "项目类型", "项目所在地", "需求描述",
        ])
        local_tz = timezone.get_current_timezone()
        for c in qs:
            writer.writerow([
                c.id,
                timezone.localtime(c.created_at, local_tz).strftime("%Y-%m-%d %H:%M:%S"),
                c.name, c.company, c.phone, c.email,
                c.project_type, c.location, c.description,
            ])

        messages.success(request, "已导出 " + str(qs.count()) + " 条联系表单记录")
        return response