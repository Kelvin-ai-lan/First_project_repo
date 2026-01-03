def build_profile(first, last, complexion, height: float, **user_info):
 """Build a dictionary containing everything we know about a user."""
 user['first_name'] = first
 user['last_name'] = last
 user['complexion'] = complexion
 user['Height'] = height

 user.update(user_info)


 return user
user = {}
user_profile = build_profile('kelvin', 'ohanugo','black', 6.6,location='nigeria',field='Computer programming')
print(user_profile)
