from django.db import migrations


def clear_numeric_slugs(apps, schema_editor):
    """清掉纯数字的 slug，让这些资源的 URL 回退到 /r/<pk>/。

    历史问题：「雷电模拟器 9」这类标题 slugify 后只剩 "9"，
    生成的 /r/9/ 会被详情路由当成主键 pk=9 解析，指到别的资源。
    """
    for model_name in ("Resource", "Category", "Tag"):
        model = apps.get_model("resources", model_name)
        ids = [
            obj.pk
            for obj in model.objects.exclude(slug="").only("pk", "slug").iterator()
            if obj.slug.isdigit()
        ]
        if ids:
            model.objects.filter(pk__in=ids).update(slug="")


class Migration(migrations.Migration):

    dependencies = [
        ("resources", "0002_alter_downloadlink_file_alter_resource_cover_image"),
    ]

    operations = [
        migrations.RunPython(clear_numeric_slugs, migrations.RunPython.noop),
    ]
