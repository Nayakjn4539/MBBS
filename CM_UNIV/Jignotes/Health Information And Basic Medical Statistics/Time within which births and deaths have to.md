---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 576
---

# Time within which births and deaths have to

### Time Limit for Registration under the Central Births and Deaths Registration Act, 1969

Under the Central Births and Deaths Registration Act, 1969, the uniform time limit across India for registering **both births and deaths** is **<u>21 days</u>** from the date of occurrence. 

#### Guidelines for Delayed Registration
If a birth or death is not registered within the stipulated 21-day window, specific protocols, late fees, and authoritative permissions are required depending on the duration of the delay:

| Time of Registration | Additional Requirements |
| :--- | :--- |
| **Within 21 days** | None (Registration is free of charge) |
| **Delay > 21 days but < 30 days** | Payment of a prescribed late fee |
| **Delay > 30 days but < 1 year** | Late fee + Written permission/affidavit from a notary public |
| **Delay > 1 year** | Late fee + Order from a Class I Officer / Executive Magistrate |

*Additional Rules to Remember:*
*   **Name Registration:** Registering the name of the child is free within 12 months of birth registration. After 12 months and up to 15 years, a nominal fee of Rupees 5.00 is charged.
*   **Penalty:** In case of absolute default, a fine of up to Rs. 50 can be imposed.
*   **Recent Amendment:** Since October 2017, providing an Aadhaar number is a must for the registration of a death certificate.

#### Mnemonic to Remember the Registration Time
**"21 BAD"**
*   **21** days
*   **B**irths
*   **A**nd
*   **D**eaths

*(Funny tip: You officially hit full legal adulthood at **21**, so **21** marks the beginning of adulthood and the exact deadline for **B**irths **A**nd **D**eaths!)*

#### Public Health & Clinical Relevance
*   **Foundation of Vital Statistics:** Compulsory and continuous registration of these events provides the most reliable source of health information and demographic changes in a community.
*   **Formulating Health Indices:** Complete registration provides the exact denominators (like total live births) needed to accurately calculate critical health indicators such as the *Infant Mortality Rate (IMR)*, *Maternal Mortality Ratio (MMR)*, and *Under-5 Mortality Rate*.
*   **Health Planning:** It helps administrators and epidemiologists assess the health status of a population, track the success of National Health Programs, and plan the allocation of medical resources (like vaccines and maternal care centers).

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of Birth and Death registration from day 0 to >1 year with respective late fees and required authoritative permissions for delayed registration

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
