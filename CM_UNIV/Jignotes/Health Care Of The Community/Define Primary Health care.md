---
status: pending
tags: []
subject: Community medicine
topic: Health Care Of The Community
up: 372
---

# Define Primary Health care

### Definition of Primary Health Care (PHC)

**Primary Health Care** is officially defined as **"essential health care"** that is based on practical, scientifically sound, and socially acceptable methods and technology. It is made **universally accessible** to individuals and families in the community through their **full participation** and at a **cost that the community and the country can afford** to maintain at every stage of their development in the spirit of self-reliance and self-determination.

*   **Origin:** This definition was given and universally adopted at the International Conference at **Alma-Ata (USSR) in 1978**.
*   **Core Concept:** It forms an integral part of the country's health system and represents the **first level of contact** of individuals, the family, and the community with the national health system. It brings health care as close as possible to where people live and work.

> [!warning] Diagram Alert
> A pyramid diagram showing the 3-tiers of the healthcare delivery system with Primary Health Care at the broad base, Secondary Care in the middle, and Tertiary Care at the apex, demonstrating that PHC caters to the majority of the population's needs 

---

### Hallmarks of Primary Health Care

The foundational attributes of PHC can be easily remembered as the **4 A's**:
1.  **A**ffordability
2.  **A**cceptability
3.  **A**ccessibility
4.  **A**vailability

---

### The Four Pillars (Principles) of Primary Health Care

The successful implementation of PHC relies on four fundamental principles:

1.  **Equitable Distribution:** Health services must be shared equally by all people irrespective of their ability to pay. It aims to shift the centre of gravity of health care from urban hospitals to rural areas where the majority of the population lives.
2.  **Community Participation:** The meaningful involvement of individuals and families in the planning, implementation, and maintenance of health services. *Example: Use of ASHA workers and trained dais (traditional birth attendants) selected directly from the community*.
3.  **Intersectoral Coordination:** Health cannot be improved by the health sector alone. It requires the planned cooperation of other sectors such as agriculture, animal husbandry, education, housing, public works, and communication.
4.  **Appropriate Technology:** The use of technology that is scientifically sound, adaptable to local needs, acceptable to the users, and maintainable by the people themselves using local resources (e.g., Oral Rehydration Solution packets rather than costly IV fluids).

> **💡 Mnemonic to remember the 4 Pillars:**
> **I** **C**an **A**lways **E**xcel 
> *(**I**ntersectoral coordination, **C**ommunity participation, **A**ppropriate technology, **E**quitable distribution)*

---

### The 8 Essential Elements of Primary Health Care

The Alma-Ata Declaration outlined eight essential components of PHC. 

> **💡 Mnemonic to remember the 8 Elements:**
> Just remember the word **E L E M E N T S**!

*   **E** - **E**ducation concerning prevailing health problems and the methods of identifying, preventing, and controlling them.
*   **L** - **L**ocally endemic disease prevention and control.
*   **E** - **E**ssential drugs provision.
*   **M** - **M**aternal and child health care, including family planning.
*   **E** - **E**PI (Expanded Programme on Immunization) against major infectious diseases.
*   **N** - **N**utritional food supplement, adequate supply of safe food, and proper nutrition.
*   **T** - **T**reatment of common communicable/non-communicable diseases and injuries.
*   **S** - **S**afe water supply and basic sanitation.

---

### 🩺 Clinical & Practical Relevance in India

In the Indian public health framework, the concept of Primary Health Care is put into clinical practice via a network of grassroots health centres and workers:
*   **Sub-centres:** The most peripheral outpost for 3,000 (hilly/tribal areas) to 5,000 (plain areas) populations, staffed by Male and Female Multipurpose Workers (MPWs).
*   **Primary Health Centres (PHCs):** The first port of call to a qualified medical doctor in the public sector, catering to 20,000 (hilly/tribal areas) to 30,000 (plain areas) populations. A PHC acts as a referral unit for 6 sub-centres and has 4–6 beds for basic indoor patient care.
*   **Village Level Workers:** Health services are brought to the doorstep by **ASHA** (Accredited Social Health Activist) workers, Anganwadi workers, and trained local dais.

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
