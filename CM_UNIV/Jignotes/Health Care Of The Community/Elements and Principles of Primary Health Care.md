---
status: Exam2
tags: []
subject: Community medicine
topic: Health Care Of The Community
up: 365
---

# Elements and Principles of Primary Health Care

### <u>**Primary Health Care (PHC)**</u>

**Definition:** 
According to the Alma-Ata Declaration (1978), Primary Health Care is defined as:
*"<u>Essential health care</u> made <u>universally accessible</u> to individuals and acceptable to them, through their <u>full participation</u> and at a <u>cost the community and country can afford</u>."*

---

### <u>**Principles (Pillars) of Primary Health Care**</u>

There are four fundamental principles or "pillars" upon which primary health care is built. 

**Mnemonic:** ***"<u>E</u>ating <u>C</u>hocolates <u>I</u>ncreases <u>A</u>ppetite"***
1. **<u>E</u>**quitable Distribution
2. **<u>C</u>**ommunity Participation
3. **<u>I</u>**ntersectoral Coordination
4. **<u>A</u>**ppropriate Technology

**1. Equitable Distribution**
*   Health services must be shared equally by all people, irrespective of their ability to pay, bridging the gap between the rich and poor, or urban and rural populations.
*   It shifts the center of gravity of the healthcare system from urban cities (where most resources are usually spent) to rural areas and urban slums to correct social injustice.

**2. Community Participation**
*   Universal coverage cannot be achieved without the active involvement of the local community in the planning, implementation, and maintenance of health services.
*   It relies on local resources such as manpower, money, and materials.
*   **Public Health Relevance:** The use of **ASHA** (Accredited Social Health Activist) workers, **Anganwadi workers**, and Village Health Guides in India are prime examples. Because they are selected from the local community, they overcome cultural and communication barriers effectively.

**3. Intersectoral Coordination**
*   Health cannot be achieved by the health sector alone. It requires coordination with other related sectors that influence community development.
*   Sectors include: Agriculture, animal husbandry, food, industry, education, housing, public works, and communication. 
*   It avoids unnecessary duplication of activities through joint planning.

**4. Appropriate Technology**
*   Defined as technology that is *scientifically sound, adaptable to local needs, acceptable to those who apply it, and affordable*.
*   It replaces costly, luxurious equipment with cheaper, scientifically valid, and culturally acceptable alternatives.
*   **Clinical Relevance:** The use of **Oral Rehydration Solution (ORS)** for diarrhea instead of expensive intravenous fluids, or the use of simple standpipes for water supply instead of complex household connections.

> [!warning] Diagram Alert
> A temple-like structure where the foundation is "Community Resources", the four pillars are "Equitable Distribution, Community Participation, Intersectoral Coordination, Appropriate Technology", and the roof is "Health for All"

---

### <u>**Elements of Primary Health Care**</u>

The Alma-Ata Declaration outlined 8 essential components of PHC. 

**Mnemonic:** ***ELEMENTS***

| Letter | Element | Description |
| :--- | :--- | :--- |
| **E** | **E**ducation | Education concerning prevailing health problems and the methods of identifying, preventing, and controlling them. |
| **L** | **L**ocally endemic disease | Prevention and control of locally endemic diseases (e.g., Malaria, Kala-azar in India). |
| **E** | **E**PI (Expanded Program on Immunization) | Immunization against major infectious and vaccine-preventable diseases. |
| **M** | **M**aternal and Child Health | Maternal and child health care, including family planning and reproductive health. |
| **E** | **E**ssential drugs | Provision of essential drugs to treat common ailments at the grassroots level. |
| **N** | **N**utrition | Promotion of food supply and proper nutrition to combat malnutrition. |
| **T** | **T**reatment | Appropriate treatment of common diseases and injuries. |
| **S** | **S**afe water and sanitation | An adequate supply of safe drinking water and basic sanitation facilities. |

---

### <u>**Hallmarks of Primary Health Care (The 4 A's)**</u>

To ensure the success of the principles and elements, the delivery of PHC must strictly satisfy the "4 A's":
1.  **A**ffordability
2.  **A**cceptability
3.  **A**ccessibility
4.  **A**vailability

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
