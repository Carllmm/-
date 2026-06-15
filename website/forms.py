from __future__ import annotations

import re

from django import forms

from .models import Contract

# 中国大陆手机号:1[3-9] 开头,共 11 位
_PHONE_RE = re.compile(r"^1[3-9]\d{9}$")


class ContractForm(forms.ModelForm):
    """联系表单提交用的 ModelForm。

    - name / phone 必填,长度由 model 限制
    - email 必填,使用 Django 自带 EmailValidator
    - phone 额外校验中国大陆 11 位手机号
    - 其余字段(company / project_type / location / description)选填
    """

    class Meta:
        model = Contract
        fields = ["name", "company", "phone", "email",
                  "project_type", "location", "description"]

    def clean_phone(self):
        phone = (self.cleaned_data.get("phone") or "").strip()
        if not _PHONE_RE.match(phone):
            raise forms.ValidationError("请输入有效的 11 位手机号")
        return phone

    def clean_email(self):
        email = (self.cleaned_data.get("email") or "").strip()
        if not email:
            raise forms.ValidationError("电子邮箱为必填项")
        return email
