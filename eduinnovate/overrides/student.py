import frappe


def assign_user_id(doc, method=None):
	phone = (doc.student_mobile_number or "").strip()
	first_name = (doc.first_name or "").strip()

	if phone and first_name:
		doc.user = f"{phone}-{first_name}"
		doc.flags.ignore_links = True