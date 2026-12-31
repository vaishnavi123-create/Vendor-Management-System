#vendor and order management system
class Vendor:
    def __init__(self,vendor_id,name,location,contact,rating):
        self.vendor_id=vendor_id
        self.name=name
        self.location=location
        self.contact=contact
        self.rating=rating

class VendorManagement:
    def __init__(self):
        self.vendors=[]


    def add_vendors(self,vendor):
        self.vendors.append(vendor)
        print("Vendor added successfully")


    def display_vendors(self):
        if not self.vendors:
            print("No vendors registered")
            return
        for vendor in self.vendors:
            print("Vendor ID:",vendor.vendor_id)
            print("Vendor name:",vendor.name)
            print("Location:",vendor.location)
            print("Contact:",vendor.contact)
            print("Rating:",vendor.rating)
            return
  

    def search_vendor(self,search_id):
        for vendor in self.vendors:
            if vendor.vendor_id==search_id:
                print("Vendor Found!")
                print("Name:",vendor.name)
                print("Location:",vendor.location)
                print("Contact:",vendor.contact)
                print("Rating:",vendor.rating)
                return
        print("Vendors not found")


    def high_rated_vendors(self):
        found=False

        for vendor in self.vendors:
            if vendor.rating>=4:
                print(vendor.name,vendor.rating)
                found=True

        if not found:
            print("No high-rated vendors found")


management=VendorManagement()  

v1=Vendor(101,"vaishu","hyd","7887731257",10)
v2=Vendor(102,"bindu","NZB","6378960648",5.5)
v3=Vendor(102,"rohini","Bodhan","9657508911",9.0)

management.add_vendors(v1)
management.add_vendors(v2)
management.add_vendors(v3)

print("----All Vendors---")
management.display_vendors()

print("---Search Vendor---")
management.search_vendor(102)

print("---High rated Vendors---")
management.high_rated_vendors()

