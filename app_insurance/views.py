from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser ,Agent,Client,Campaign
import random
from django.conf import settings
from django.core.mail import send_mail

# Create your views here.

# Home page
def home(request):
    return render(request,'home.html')

# Login page
def loginpage(request):
    return render(request,'loginpage.html')

def login1(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(username=username,password=password)
        if user is not None:
            if user.user_type == '1':
                login(request,user)
                return redirect('admindashboard')
            
            elif user.user_type == '2':
                login(request,user)
                return redirect('dashboardAgent')

        else:
            messages.info(request,'Invalid username or Password')
            return redirect('loginpage')
            
    
    return render(request,'loginpage.html')

# Logout
def user_logout(request):
    logout(request)
    return redirect('loginpage')

# admindashboard
@login_required
def admindashboard(request):
    total_agents = Agent.objects.count()
    total_campaigns = Campaign.objects.count()

    context = {
        'total_agents': total_agents,
        'total_campaigns': total_campaigns,

    }

    return render(request,'adminDashboard.html',context)

# admin profile
@login_required
def adminProfile(request):
    return render(request,'profileAdmin.html')

# update_adminProfile
@login_required
def update_adminProfile(request):

    user = request.user

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")

        if CustomUser.objects.exclude(id=user.id).filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("update_adminProfile")

        if CustomUser.objects.exclude(id=user.id).filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("update_adminProfile")

        user.username = username
        user.email = email
        user.save()

        messages.success(request, "Profile updated successfully")
        return redirect("update_adminProfile")

    return render(request, 'update_adminProfile.html')

# admin reset pass
def adminRestPass(request):
    if request.method == 'POST':

        current_pwd = request.POST.get('current_password')
        new_pwd = request.POST.get('new_password')
        confirm_pwd = request.POST.get('confirm_password')
        
        user = request.user

        if not user.check_password(current_pwd):
            messages.error(request, 'Current password is incorrect')
            return redirect('adminRestPass')
        if new_pwd != confirm_pwd:
            messages.error(request, 'New password and confirm password do not match')
            return redirect('adminRestPass')

        if len(new_pwd) < 6 or \
           not any(c.isupper() for c in new_pwd) or \
           not any(c.isdigit() for c in new_pwd) or \
           not any(c in '!@#$%^&*()_+-=[]{}|:;,.<>?/`~' for c in new_pwd):

            messages.error(request,'Password must be at least 6 characters, include uppercase, digit, and special character')
            return redirect('adminRestPass')

        user.set_password(new_pwd)
        user.save()

        messages.success(request, 'Password changed successfully')
        return redirect('loginpage')
    return render(request,'adminResetPass.html')



# addAgent
def addAgent(request):
    return render(request,'addAgent.html')


def addAgent1(request):
    if request.method == 'POST':
        username=request.POST['username']
        first_name=request.POST['fname']
        last_name=request.POST['lname']
        email=request.POST['email']
        mobile_number=request.POST['mobileno']
        profile_image=request.FILES['profile_image']

        if CustomUser.objects.filter(username=username).exists():
            messages.info(request,'Username Already Exists.!')
            return redirect('addAgent')
        

        if CustomUser.objects.filter(email=email).exists():
            messages.info(request,'Email Already Exists!.')
            return redirect('addAgent')
        

        if Agent.objects.filter(mobile_number=mobile_number).exists():
            messages.info(request,'Mobile Number Already exists!.')
            return redirect('addAgent')
        

        password=str(random.randint(100000,900000))
        print(password)

        user=CustomUser.objects.create_user(
            username=username,password=password,first_name=first_name,last_name=last_name,email=email,user_type='2',status=1
        )

        # create agent
        Agent.objects.create(
            user=user,mobile_number=mobile_number,profile_image=profile_image
        )


        send_mail(
            'Admin Added',
            f'username:{user.username}\npassword:{password}',
            settings.EMAIL_HOST_USER,
            [user.email]
        )
        messages.info(request,'Agent Added Successfully.')
        return  redirect('addAgent')
    return render(request,'addAgent.html')
            




# Agent Dashboard
def dashboardAgent(request):
    total_client=Client.objects.count()
    total_campaign=Campaign.objects.count()

    context={
        'total_client':total_client,
        'total_campaign':total_campaign

    }
    return render(request,'dashboardAgent.html',context)


# view all agents
def viewAgents(request):
    agents=Agent.objects.all()
    return render(request,'viewAgents.html',{'agents':agents})
# delete
def delete_agent(request, id):
    agent = Agent.objects.get(id=id)
    agent.delete()
    return redirect('viewAgents')


# edit agent

def edit_agent(request, id):
    agent = Agent.objects.get(id=id)

    if request.method == "POST":
        username = request.POST['username']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        mobile_number = request.POST['mobile_number']


        if CustomUser.objects.exclude(id=agent.user.id).filter(username=username).exists():
            messages.info(request, 'Username Already Exists.!')
            return redirect('edit_agent', id=id)

        if CustomUser.objects.exclude(id=agent.user.id).filter(email=email).exists():
            messages.info(request, 'Email Already Exists!.')
            return redirect('edit_agent', id=id)

        if Agent.objects.exclude(id=agent.id).filter(mobile_number=mobile_number).exists():
            messages.info(request, 'Mobile Number Already Exists!.')
            return redirect('edit_agent', id=id)

        agent.user.username = username
        agent.user.first_name = first_name
        agent.user.last_name = last_name
        agent.user.email = email
        agent.user.save()
        agent.mobile_number = mobile_number

        if request.FILES.get('profile_image'):
            agent.profile_image = request.FILES['profile_image']

        agent.save()

        messages.info(request, 'Agent Updated Successfully.')
        return redirect('viewAgents')

    return render(request, 'edit_agent.html', {'agent': agent})


def campaign(request):

    return render(request,'campaign.html')
# campaign
def addCampaign(request):

    agents = Agent.objects.all()

    if request.method == "POST":

        agent_id = request.POST.get('agent')
        campaignname = request.POST.get('campaignname')
        date = request.POST.get('date')
        time = request.POST.get('time')
        place = request.POST.get('place')
        image = request.FILES.get('image')


        if not agent_id:
            messages.info(request, "Please select agent")
            return redirect('addCampaign')

        if Campaign.objects.filter(campaignname=campaignname).exists():
            messages.info(request, "Campaign Already Exists!")
            return redirect('addCampaign')

        agent = Agent.objects.get(id=agent_id)

        Campaign.objects.create(
            agent=agent,
            campaignname=campaignname,
            date=date,
            time=time,
            place=place,
            image=image
        )

        messages.info(request, "Campaign Added Successfully!")
        return redirect('addCampaign')

    return render(request, 'campaign.html', {'agents': agents})

# view campaign admin
def viewCampaignAdmin(request):
    campaigns = Campaign.objects.all()
    return render(request, 'view_campaign_admin.html', {'campaigns': campaigns})

# delete campaign action button
def deleteCampaign(request, id):
    campaign = Campaign.objects.get(id=id)
    campaign.delete()

    return redirect('viewCampaignAdmin')


# edit campaign
def editCampaign(request, id):

    try:
        campaign = Campaign.objects.get(id=id)
    except Campaign.DoesNotExist:
        return redirect('viewCampaignAdmin')

    agents = Agent.objects.all()

    if request.method == "POST":

        agent_id = request.POST.get('agent')

        campaignname = request.POST.get('campaignname')
        date = request.POST.get('date')
        time = request.POST.get('time')
        place = request.POST.get('place')

        if not agent_id:
            return render(request, 'edit_campaign.html', {
                'campaign': campaign,
                'agents': agents
            })

        campaign.campaignname = campaignname
        campaign.date = date
        campaign.time = time
        campaign.place = place

        if request.FILES.get('image'):
            campaign.image = request.FILES['image']

        campaign.agent = Agent.objects.get(id=agent_id)
        campaign.save()

        return redirect('viewCampaignAdmin')

    return render(request, 'edit_campaign.html', {
        'campaign': campaign,
        'agents': agents
    })




# view campain agent
def viewCampaignAgent(request):
    agent = Agent.objects.get(user=request.user)
    campaigns = Campaign.objects.filter(agent=agent)
    return render(request, 'view_campaign_agent.html', {'campaigns': campaigns})



def addClient(request):
    if request.method == "POST":

        client_name = request.POST.get('client_name')
        company_name = request.POST.get('company_name')
        email = request.POST.get('email')
        mobile_number = request.POST.get('mobile_number')
        address = request.POST.get('address')
        profile_image = request.FILES.get('profile_image')

        # email check
        if Client.objects.filter(email=email).exists():

            messages.error(request, 'Email already exists')
            return redirect('addClient')

        # mobile check
        if Client.objects.filter(mobile_number=mobile_number).exists():

            messages.error(request, 'Mobile number already exists')
            return redirect('addClient')

        # save
        Client.objects.create(

            client_name=client_name,
            company_name=company_name,
            email=email,
            mobile_number=mobile_number,
            address=address,
            profile_image=profile_image
        )

        messages.success(request, 'Client Added Successfully')

        return redirect('addClient')

    return render(request, 'addClient.html')

# add client
def add_client(request):
    campaigns = Campaign.objects.all()
    if request.method == "POST":
        name = request.POST.get('client_name')
        email = request.POST.get('email')
        address=request.POST.get("address")
        mobile_number = request.POST.get('phone')
        income = request.POST.get('income')
        childrens = request.POST.get('childrens')
        any_insurance = request.POST.get('any_insurance')
        adharnumber = request.POST.get('adharnumber')
        pancard = request.POST.get('pancard')
        profile_image = request.FILES.get('profile_image')
        campaign_id = request.POST.get('campaign')
        selected_campaign = Campaign.objects.get(id=campaign_id)

        # Validations
        if Client.objects.filter(email=email).exists():
            messages.error(request,'Email already Exists!')
            return redirect('add_client')

        if Client.objects.filter(mobile_number=mobile_number).exists():
            messages.error(request,'Mobile Number already exists.')
            return redirect('add_client')
        
        # Aadhar validation
        if Client.objects.filter(adharnumber=adharnumber).exists():
            messages.error(request,'Aadhar Number already exists.')
            return redirect('add_client')
        
        if Client.objects.filter(pancard=pancard).exists():
            messages.error(request,'Pancard Number already exists.')
            return redirect('add_client')

        Client.objects.create(
            name=name,
            email=email,
            address=address,
            mobile_number=mobile_number,
            income=income,
            childrens=childrens,
            any_insurance=any_insurance,
            adharnumber=adharnumber,
            pancard=pancard,
            profile_image=profile_image,
            campaign=selected_campaign
        )

        messages.success(request, "Client Added Successfully")
        return redirect('viewClients')
    return render(request, 'add_client.html', {'campaigns': campaigns})

# clientAllDetails

def clientAllDetails(request,id):
    client = Client.objects.get(id=id)
    return render(request, 'clientAllDetails.html', {'client': client})


# view client
def viewClients(request):
    agent = Agent.objects.get(user=request.user)
    clients = Client.objects.filter(campaign__agent=agent)

    return render(request, 'viewClients.html', {'clients': clients})

# delete client
def delete_client(request, id):
    client = Client.objects.get(id=id)
    client.delete()

    messages.success(request, "Client Deleted Successfully")
    return redirect('viewClients')

# edit client
def edit_client(request, id):
    client = Client.objects.get(id=id)
    campaigns = Campaign.objects.all()

    if request.method == "POST":

        client.name = request.POST.get('client_name')
        client.email = request.POST.get('email')
        client.mobile_number = request.POST.get('phone')
        client.income = request.POST.get('income')
        client.address = request.POST.get('address')
        client.childrens = request.POST.get('childrens')
        client.any_insurance = request.POST.get('any_insurance')
        client.adharnumber = request.POST.get('adharnumber')
        client.pancard = request.POST.get('pancard')

        campaign_id = request.POST.get('campaign')

        if campaign_id:
            client.campaign = Campaign.objects.get(id=campaign_id)

        if request.FILES.get('profile_image'):
            client.profile_image = request.FILES.get('profile_image')

        client.save()
        messages.success(request, "Client Updated Successfully")
        return redirect('viewClients')

    return render(request, 'edit_client.html', {'client': client,'campaigns': campaigns})

# viewClientAmin side
def viewClientAmin(request):

    clients = Client.objects.all()

    return render(request, 'viewClientAdmin.html', {'clients': clients})


# agent profile
@login_required(login_url='loginpage')
def agentProfile(request):

    agent = Agent.objects.get(user=request.user)

    return render(request, 'agentProfile.html', {'agent': agent})


# update profilee
def update_agentProfile(request):

    agent = Agent.objects.get(user=request.user)

    user = request.user

    if request.method == "POST":

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        mobile_number = request.POST.get('mobile_number')

        profile_image = request.FILES.get('profile_image')

        # username validation
        if CustomUser.objects.exclude(id=user.id).filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('update_agentProfile')

        if CustomUser.objects.exclude(id=user.id).filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('update_agentProfile')

        if Agent.objects.exclude(user=user).filter(mobile_number=mobile_number).exists():
            messages.error(request, 'Mobile number already exists')
            return redirect('update_agentProfile')

        user.first_name = first_name
        user.last_name = last_name
        user.username = username
        user.email = email
        user.save()
        agent.mobile_number = mobile_number

        if profile_image:

            agent.profile_image = profile_image

        agent.save()

        messages.success(request, 'Profile Updated Successfully')

        return redirect('agentProfile')

    return render(request, 'update_agentProfile.html', {'agent': agent})


def agentRestPass(request):
    if request.method == 'POST':

        current_pwd = request.POST.get('current_password')
        new_pwd = request.POST.get('new_password')
        confirm_pwd = request.POST.get('confirm_password')
        
        user = request.user

        if not user.check_password(current_pwd):
            messages.error(request, 'Current password is incorrect')
            return redirect('agentResetPass')
        if new_pwd != confirm_pwd:
            messages.error(request, 'New password and confirm password do not match')
            return redirect('agentResetPass')

        if len(new_pwd) < 6 or \
           not any(c.isupper() for c in new_pwd) or \
           not any(c.isdigit() for c in new_pwd) or \
           not any(c in '!@#$%^&*()_+-=[]{}|:;,.<>?/`~' for c in new_pwd):

            messages.error(request,'Password must be at least 6 characters, include uppercase, digit, and special character')
            return redirect('agentResetPass')

        user.set_password(new_pwd)
        user.save()

        messages.success(request, 'Password changed successfully')
        return redirect('loginpage')
    return render(request,'agentResetPassword.html')



# view all clients added by agent
def clients_agent(request, agent_id):

    clients = Client.objects.filter(campaign__agent_id=agent_id)
    return render(request, 'agent_clients.html', {'clients': clients})