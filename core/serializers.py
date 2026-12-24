from djoser.serializers import UserCreateSerializer as djoserUserCreateSerializer
from djoser.serializers import UserSerializer as djoserUserSerializer

class UserCreateSerializer(djoserUserCreateSerializer):
    class Meta(djoserUserCreateSerializer.Meta):
        fields = ['id','username','first_name','last_name','password','email']

class UserSerializer(djoserUserSerializer):
    class Meta(djoserUserSerializer.Meta):
        fields = ['id', 'username', 'first_name', 'last_name', 'email']
