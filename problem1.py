def get_phone_number(contacts: dict[str, str], search_name: str) -> str:
	for i in contacts:
		if i==search_name:
			return contacts[i]
	return 'Topilmadi'

contacts = {
    "Ali": "+998901112233",
    "Vali": "+998909998877",
    "Hasan": "+998938889900"
}
print(get_phone_number(contacts, 'Ali'.capitalize()))