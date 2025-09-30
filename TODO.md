# TODO: Fix "Need Help with Your Application?" Section

## Completed Steps
- [x] Updated API endpoint in `Frontend/School Website Project/script.js` from `/api/contacts/` to `/api/contacts/custom/` to match the expected data structure.

## Remaining Steps
- [ ] Start the Django backend server on `localhost:8000`.
- [ ] Run the `populate_schooldata.py` management command to ensure `SchoolData` with `data_type='contacts'` has the correct contact information.
- [ ] Test the admissions page to verify that the "need help" section loads the contact information correctly.
- [ ] If issues persist, check browser console for errors and verify the API response.

## Notes
- The backend must be running for the API calls to succeed.
- The `ContactsView` at `/api/contacts/custom/` returns the correct JSON structure expected by the frontend.
- If the backend is not running or data is missing, the section will show an error message with a retry option.
