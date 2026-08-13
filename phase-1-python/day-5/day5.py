Po = {
    "vendor": "Acme", "Amount": 11000, "vendor_blocked": True
}
if Po["vendor_blocked"] == True:
    print("PO Rejected : Vendor is blocked")
elif Po["Amount"] > 12000:
    print("Requires Manager Approval")
elif Po["Amount"] >10000:
    print("Requires Supervisor Approval")
else:
    print("Auto-Approved")