---
status: pending
tags: []
subject: Community medicine
topic: International Health
up: 642
---

# What are the functions of Indian Red Cross Society

### **Indian Red Cross Society (IRCS)**

The Indian Red Cross Society (IRCS) was established by an Act of the Indian Legislature in 1920. With a vast network of over 400 branches spread across India, it functions as a critical voluntary health agency and an auxiliary to the country's formal healthcare system.

#### **Core Objectives**
The IRCS operates on three fundamental objectives:
1. Improvement of health
2. Prevention of disease
3. Mitigation of suffering

> [!warning] Diagram Alert
> Flowchart showing the 3 core objectives of the Indian Red Cross Society branching out into its 7 major public health functions

---

#### **Key Functions of the Indian Red Cross Society**

**1. Relief Work (Disaster Management)**
*   When natural or man-made disasters strike (e.g., earthquakes, floods, droughts, famines, cyclones, and epidemics), the IRCS immediately mobilizes its resources to rescue and provide relief to affected populations.
*   It extends medical relief to the community through both static and mobile units.

**2. Milk and Medical Supplies**
*   The society routinely distributes essential relief supplies such as milk powder, medicines, vitamin tablets, and cod liver oil.
*   These supplies are regularly provided to hospitals, dispensaries, maternity and child welfare centers, schools, orphanages, and famine-stricken areas.

**3. Care of Armed Forces**
*   **Wartime:** Provides primary care and support for the sick and wounded members of the armed forces. 
*   **Peacetime:** Supplies military hospitals with comfort goods like newspapers, periodicals, and musical instruments. 
*   **Rehabilitation:** Runs the **Red Cross Home in Bangalore**, a fully equipped and pioneering hospital dedicated to the care of permanently disabled ex-servicemen.

**4. Maternal and Child Welfare Services**
*   The IRCS has done pioneering work in MCH and functions as an extension of the state's health services.
*   It directly administers or affiliates with a large number of maternity and child welfare centers across the nation. 
*   It operates a specialized *Bureau of Maternity and Child Welfare*, which provides financial aid and technical advice for establishing model MCH centers.

**5. Blood Banks and First Aid**
*   **Blood Banking:** Plays a massive role in the promotion of voluntary blood donation and maintains a vast network of blood banks (e.g., 51 blood banks across 11 states).
*   **First Aid Training:** Through its wing, the *St. John Ambulance Association*, the IRCS has trained lakhs of men and women in first aid, home nursing, and allied paramedical fields.

**6. Family Planning**
*   Actively participates in population stabilization by running numerous family planning clinics in several states across India.

**7. Junior Red Cross**
*   This is one of the most active youth sections of the IRCS. 
*   It provides opportunities for lakhs of boys and girls to actively participate in village upliftment, anti-epidemic campaigns, and first-aid work. 
*   It heavily promotes international friendliness, understanding, and fraternity among the youth.

---

#### **Mnemonic to Remember the Functions**
To easily recall the 7 core functions, remember: 
**"<u>B</u>loody <u>M</u>osquitoes <u>A</u>re <u>R</u>eally <u>F</u>rustrating <u>M</u>y <u>J</u>ourney!"**

*   **<u>B</u>**lood Banks & First Aid
*   **<u>M</u>**aternal & Child Welfare
*   **<u>A</u>**rmed Forces Support
*   **<u>R</u>**elief Work (Disaster Management)
*   **<u>F</u>**amily Planning
*   **<u>M</u>**ilk & Medical Supplies
*   **<u>J</u>**unior Red Cross

---

#### **Public Health & Clinical Relevance**
The Indian Red Cross Society plays an indispensable role during the **golden hours** of disaster triage and mass-casualty events where government infrastructure may be temporarily overwhelmed. Additionally, the robust blood banking network established by the IRCS is clinically vital for managing emergency obstetric hemorrhage, trauma, and severe anemia cases in both public and private healthcare setups.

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
