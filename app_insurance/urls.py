from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('loginpage/',views.loginpage, name="loginpage"),
    path('login1',views.login1,name="login1"),
    path('user_logout/', views.user_logout, name='user_logout'),
    # admin
    path('admindashboard/',views.admindashboard,name="admindashboard"),
    path('addAgent/',views.addAgent,name="addAgent"),
    path('addAgent1/',views.addAgent1, name='addAgent1'),
    path('viewAgents/',views.viewAgents,name="viewAgents"),
    path('adminProfile/',views.adminProfile,name="adminProfile"),
    path('update_adminProfile/',views.update_adminProfile,name="update_adminProfile"),
    path('adminRestPass/',views.adminRestPass,name="adminRestPass"),
    path("campaign/",views.campaign,name="campaign"),
    path('addCampaign/',views.addCampaign,name="addCampaign"),
    path('viewClientAmin/',views.viewClientAmin,name="viewClientAmin"),
    path('viewCampaignAdmin/',views.viewCampaignAdmin,name="viewCampaignAdmin"),

    path('edit-agent/<int:id>/', views.edit_agent, name='edit_agent'),
    path('delete-agent/<int:id>/', views.delete_agent, name='delete_agent'),
    path('clients_agent/<int:agent_id>/',views.clients_agent,name="clients_agent"),

# campaign
    path('editCampaign/<int:id>/', views.editCampaign, name='editCampaign'),
    path('deleteCampaign/<int:id>/', views.deleteCampaign, name='deleteCampaign'),



    # agent
    path('dashboardAgent/',views.dashboardAgent,name="dashboardAgent"),
    path('addClient/', views.addClient, name='addClient'),
    path('viewClients/', views.viewClients, name='viewClients'),
    path('agentProfile/', views.agentProfile, name='agentProfile'),
    path('update_agentProfile/', views.update_agentProfile, name='update_agentProfile'),
    path('agentRestPass/',views.agentRestPass,name="agentRestPass"),
    path('viewCampaignAgent/',views.viewCampaignAgent,name="viewCampaignAgent"),

    path('add-client/', views.add_client, name='add_client'),
    path('clientAllDetails/<int:id>/',views.clientAllDetails,name="clientAllDetails"),

    path('edit-client/<int:id>/', views.edit_client, name='edit_client'),
    path('delete-client/<int:id>/', views.delete_client, name='delete_client'),






]