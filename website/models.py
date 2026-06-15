from django.db import models


class Contract(models.Model):
    """联系表单提交记录"""

    name = models.CharField("姓名", max_length=50)
    company = models.CharField("公司/单位", max_length=100, blank=True)
    phone = models.CharField("联系电话", max_length=20)
    email = models.EmailField("电子邮箱")
    project_type = models.CharField("项目类型", max_length=50, blank=True)
    location = models.CharField("项目所在地", max_length=100, blank=True)
    description = models.TextField("需求描述", blank=True)
    created_at = models.DateTimeField("提交时间", auto_now_add=True)

    class Meta:
        db_table = "Contract"
        verbose_name = "联系表单"
        verbose_name_plural = "联系表单"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.phone})"
