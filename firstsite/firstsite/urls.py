# from django.contrib import admin
# from django.urls import path, include
# from sportsmen.views import index, sports, pageNotFound   # 导入 pageNotFound
# from django.http import HttpResponseNotFound

# def pageNotFound(request, exception):
#     return HttpResponseNotFound("<h1>自定义 404 页面 - 页面未找到</h1>")

# handler404 = pageNotFound   # 放在 urlpatterns 之前或之后均可

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', include('sportsmen.urls')),
# ]




from django.contrib import admin
from django.urls import path, include
from django.conf import settings          # 导入 settings
from django.conf.urls.static import static  # 导入 static 辅助函数
from sportsmen.views import index, sports, pageNotFound

handler404 = pageNotFound

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sportsmen.urls')),
]

# 添加媒体文件的路由（仅在 DEBUG=True 时生效）
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
