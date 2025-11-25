from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Feature, Interaction

class StatsViewSet(viewsets.ViewSet):
    @action(detail=False,methods=['Get'])
    def overview(self, request):
       total_users=User.objects.count()
       total_interactions = Interaction.objects.count()
       feature_usage = {
            f.name: Interaction.objects.filter(feature=f).count()
            for f in Feature.objects.all()
        }
       return Response({
            "total_users": total_users,
            "total_interactions": total_interactions,
            "feature_usage": feature_usage
        })
    @action(detail=True, methods=['GET'])
    def user(self, request, pk=None):
     user = User.objects.get(pk=pk)
     interactions = Interaction.objects.filter(user=user)
     total_interactions = interactions.count()
     feature_usage = {
    f.name: interactions.filter(feature=f).count()
    for f in Feature.objects.all()
}
     return Response({
    "user": user.username,
    "total_interactions": total_interactions,
    "feature_usage": feature_usage
})
    @action(detail=False, methods=['get'], url_path=r'feature/(?P<name>[^/.]+)')
    def feature(self, request, name=None):

  
     feature = Feature.objects.filter(name=name).first()
     if not feature:
        return Response({"error": "Feature not found"}, status=404)
     interactions = Interaction.objects.filter(feature__name=name)
     total_interactions = interactions.count()
     return Response({
        "feature": name,
        "total_interactions": total_interactions,
    })
