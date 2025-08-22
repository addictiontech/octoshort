import frappe

from frappe.website.path_resolver import resolve_path as original_resolve_path

def path_resolver(path: str):
    #TODO: not handling "/gin"
    
    if frappe.db.exists("Short Link", {"short_link": path}):
        #redirect
        short_link = frappe.db.get_value(
            "Short Link", {"short_link": path}, ["destination_url", "name"], as_dict=True
            )
        
        # capture click information
        click = frappe.new_doc("Short Link Click")
        
        request_headers = frappe.request.headers
        short_link.ip = frappe.request.headers.get("X-Real_Ip")
        click.user_agent = request_headers.get("User-Agent")
        click.referer = request_headers.get("Referer")
        
        click.link = short_link.name
        click.insert().submit()
        frappe.db.commit() # to remove once myISAM

        frappe.redirect(short_link.destination_url)

    #else pass it on!
    return original_resolve_path(path)

    