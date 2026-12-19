---
status: pending
tags: []
subject: Community Medicine
topic: National Health Programmes
up: 100.4
---
# ASHA links health care delivery with community

### ASHA: The Vital Link Between Health Care Delivery and Community

The **Accredited Social Health Activist** (ASHA) is a trained female community health activist introduced under the [[National Family Welfare Program\|National Rural Health Mission (NRHM)]]. She acts as the **central pillar** and the most effective interface between the community and the public health system.

#### 1. Why ASHA is the Ideal Link?
To ensure she is accepted by the community and understands their specific needs, specific selection criteria are mandated:
*   **Resident:** Must be a resident of the village (creates trust and accessibility).
*   **Demographic:** Preferably a woman (married/widowed/divorced) in the age group of **25 to 45 years**.
*   **Literacy:** Formal education up to **Class VIII** (recently updated to Class X in some guidelines) to handle record-keeping.
*   **Selection:** Chosen by and accountable to the **Village Panchayat** (Community ownership).

#### 2. Mechanisms of Linking Health Delivery to Community
ASHA bridges the gap through specific functions that bring health services to the doorstep and mobilize the community to access higher centers.

**A. Facilitator of Health Services**
*   **Mobilization:** She mobilizes the community to access health services at the Anganwadi/[[Levels of Health Care|Sub-centre]]/Primary Health Centre (PHC), such as immunization, antenatal check-ups (ANC), and sanitation services.
*   **Escort Function:** She accompanies pregnant women and children requiring treatment to the nearest pre-identified health facility.
*   **Depot Holder:** She makes essential health provisions available directly within the village, acting as a depot holder for:
    *   [[Acute Diarrhoeal Diseases|ORS]] packets
    *   Iron Folic Acid (IFA) tablets
    *   Chloroquine
    *   Disposable delivery kits
    *   Oral Pills and [[Family Planning Methods|Condoms]].

**B. Creator of Awareness (IEC)**
*   She creates awareness on health determinants like nutrition, basic sanitation, and hygienic practices.
*   She counsels women on **birth preparedness**, safe delivery, breastfeeding, complementary feeding, and contraception.

**C. Primary Care Provider**
*   She provides primary medical care for minor ailments like diarrhea, fever, and first aid for minor injuries.
*   She acts as a **DOTS provider** under the [[National Tuberculosis Elimination Program\|National Tuberculosis Elimination Programme (NTEP)]].

#### 3. Role in National Health Programmes (The Link in Action)

| Programme | ASHA's Linking Role |
| :--- | :--- |
| **Janani Suraksha Yojana (JSY)** | She identifies beneficiaries, facilitates registration, and escorts pregnant women for **institutional delivery**. She is the specific link worker for JSY. |
| **Home Based Newborn Care ([[Intranatal and Postnatal Care\|HBNC]])** | She visits newborns at home (6 visits for institutional, 7 for home deliveries) to screen for danger signs and refer to the hospital if needed. |
| **Family Planning** | She delivers contraceptives at the doorstep (Home Delivery of Contraceptives scheme). |
| **Disease Control** | She informs the PHC about births, deaths, and unusual outbreaks (e.g., fever with rash) in the community. |

> [!warning] Diagram Alert
> Flowchart showing ASHA in the center. Arrows pointing FROM Community TO ASHA (Health needs, Vital events). Arrows pointing FROM ASHA TO Sub-centre/PHC (Referrals, Reports). Arrows pointing FROM Health System TO ASHA (Drugs, Training, Incentives). Arrows pointing FROM ASHA TO Community (Drugs, Awareness, Escort).

#### 4. Coordination with Other Functionaries
To effectively link the community with the system, ASHA works in coordination with:
*   **Anganwadi Worker (AWW):** Collaborates for organizing Health Days and nutrition supplements.
*   **Auxiliary Nurse Midwife (ANM):** The ANM holds weekly/fortnightly meetings with ASHA to guide her and update eligible couple registers. The ASHA acts as a bridge between the ANM and the village.

#### 5. Mnemonic for ASHA's Functions
To remember how she links the system: **"ASHAS"**

*   **A** - **A**wareness creator (IEC on health)
*   **S** - **S**upplies (Depot holder for drugs/condoms)
*   **H** - **H**ome Visits (HBNC, escorting patients)
*   **A** - **A**ctivist (Mobilizing community for immunization/ANC)
*   **S** - **S**urveillance (Notifying births/deaths/outbreaks)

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
