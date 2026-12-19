---
status: Exam2
tags: []
subject: Community medicine
topic: International Health
up: 637
---

# Health work of bilateral agencies

### UNDERSTANDING BILATERAL HEALTH AGENCIES

Bilateral agencies are governmental bodies of a single developed country that provide direct financial, technical, and commodity assistance to another country to promote health, economic, and social development. Every country is a potential source of health humanitarian assistance for other nations. 

Here are the major bilateral agencies that have significantly contributed to India's public health landscape:

#### 1. USAID (United States Agency for International Development)
*   **Origin:** Created in 1961 by the US Government. 
*   **Accompanying Agencies:** Assistance is also channeled through *Public Law 480 (Food for Peace)* and the *US Export-Import Bank*.
*   **Core Contributions in India:** Has historically supported malaria eradication, nursing and medical education, water supply and sanitation, and family planning. 
*   **Recent Focus:** Massive financial and technical assistance for HIV/AIDS control, notably funding the **APAC Project** in Tamil Nadu and the **AVERT project** in Maharashtra through the National AIDS Control Organization (NACO).

#### 2. The Colombo Plan
*   **Origin:** Conceived in a meeting of Commonwealth Foreign Ministers in Colombo in 1950. 
*   **Membership:** Comprises 20 developing countries in South/South-East Asia and 6 developed non-regional members (USA, UK, Canada, Australia, New Zealand, and Japan).
*   **Core Contributions in India:**
    *   **AIIMS, New Delhi:** Established with financial assistance from New Zealand.
    *   **Cancer Care:** Supply of *Cobalt Therapy Units* to various medical institutions in India by Canada.
    *   **Human Resources:** Provision of fellowships for the advanced training of health personnel.

#### 3. DANIDA (Danish International Development Agency)
*   **Origin:** Funded by the Government of Denmark.
*   **Core Contributions in India:** Supported major national health programs, characteristically prefixed with "DAN":
    *   **DANPCB:** National Program for Control of Blindness (initiated in 1978). Assisted with mobile units, equipment, and setting up District Blindness Control Societies.
    *   **DANLEP:** National Leprosy Eradication Program (launched in 1986). Supported infrastructural strengthening and deformity care in MP, Orissa, and Tamil Nadu.
    *   **DANTB:** Revised National Tuberculosis Control Program (initiated in 1996).

#### 4. SIDA (Swedish International Development Agency)
*   **Origin:** Sweden.
*   **Core Contributions in India:** Specifically assisted the National Tuberculosis Control Programme since 1979.
*   **Logistics:** Supplied crucial diagnostic and therapeutic tools like X-ray units, microscopes, and anti-TB drugs.

#### 5. DFID (Department for International Development)
*   **Origin:** British Government (UK).
*   **Core Objectives:** Eliminating world poverty and achieving universal primary education and gender equality.
*   **Core Contributions in India:** Focused public health activities in four states (Madhya Pradesh, Andhra Pradesh, Orissa, West Bengal) supporting reproductive health, HIV/AIDS control, community eye care, and polio eradication.

#### 6. Other Notable Bilateral Agencies
*   **AusAID (Australian Agency for International Development):** Assists developing countries to reduce poverty and attain sustainable development.
*   **CDC (Centers for Disease Control and Prevention):** A US-based agency working globally to protect public health and safety through the prevention and control of disease, injury, and disability.

---

### SUMMARY TABLE: BILATERAL AGENCIES AND THEIR IMPACT

| Bilateral Agency | Parent Country | Notable Health Contributions in India |
| :--- | :--- | :--- |
| **USAID** | USA | Malaria control, HIV/AIDS (APAC & AVERT projects), Family planning |
| **Colombo Plan** | Multiple (NZ, Canada) | Establishment of AIIMS Delhi (NZ), Cobalt therapy units for cancer (Canada) |
| **DANIDA** | Denmark | DANLEP (Leprosy), DANPCB (Blindness), DANTB (Tuberculosis) |
| **SIDA** | Sweden | X-ray units, microscopes, and drugs for Tuberculosis control |
| **DFID** | United Kingdom | Polio eradication, reproductive health, and community eye care in select states |

---

### 🧠 MNEMONIC TO REMEMBER BILATERAL AGENCIES

To easily recall the major bilateral agencies working in the health sector, remember this funny phrase: 
**"<u>U</u>ncle <u>C</u>olin <u>D</u>rives <u>S</u>afely <u>D</u>own <u>A</u>ustralia"**

*   **<u>U</u>** - **U**SAID
*   **<u>C</u>** - **C**olombo Plan
*   **<u>D</u>** - **D**ANIDA
*   **<u>S</u>** - **S**IDA
*   **<u>D</u>** - **D**FID
*   **<u>A</u>** - **A**usAID

---

### 🩺 CLINICAL RELEVANCE

While reading about agencies might feel purely administrative, their impact is seen every day in clinical and hospital practice:
*   Every time you use a **Cobalt-60 radiotherapy machine** for an oncology patient, remember the initial boost for these units came from Canada via the *Colombo Plan*.
*   Every time you refer a patient for a free **Cataract Surgery** with an intraocular lens (IOL) under the National Program for Control of Blindness, remember that the infrastructural setup (mobile units, District Blindness Control Societies) was heavily augmented by *DANIDA*.
*   When managing an **HIV/AIDS** patient in an ART center, know that logistics and grassroots programs targeting high-risk groups (like AVERT) are sustained by massive grants from *USAID*.

> [!warning] Diagram Alert
> A flowchart showing the flow of technical and financial resources from major bilateral agencies (USAID, DANIDA, SIDA, DFID) converging into specific National Health Programs (NACP, NPCB, RNTCP, NLEP) in India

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
