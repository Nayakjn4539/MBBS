---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 180
---

# Active case finding in tuberculosis

### **Active Case Finding (ACF) in Tuberculosis**

**Active Case Finding (ACF)** is a provider-initiated strategy aimed at actively searching for Tuberculosis (TB) patients among vulnerable and high-risk populations in the community, rather than waiting for symptomatic patients to seek care at health facilities (Passive Case Finding). Introduced systematically in India around 2017, it is a core pillar of the **National Strategic Plan (2017-2025) for TB Elimination**.

#### **Why is Active Case Finding Important?**
*   **Breaks the Chain of Transmission:** A single untreated infectious pulmonary TB patient can infect 10–15 people in a year. ACF detects cases early, isolating the source of infection sooner.
*   **Reaches the "Unreached":** Identifies the "missed millions" who face barriers to accessing healthcare due to distance, loss of daily wages, or social stigma.
*   **Reduces Financial Burden:** Early detection curtails the patient's out-of-pocket expenditure and prevents catastrophic economic loss to the family. 

---

#### **Target Populations for Active Case Finding**
ACF prioritizes populations where the prevalence or incidence of TB is significantly higher than the general community. 

> **💡 Mnemonic to remember ACF Target Populations:** 
> Think of who delivers the healthcare to every corner of the community... The **POSTMAN**!
> 
> *   **<u>P</u>**risons (Correctional facilities)
> *   **<u>O</u>**rphanages & **<u>O</u>**ld age homes
> *   **<u>S</u>**lums (Urban deprived areas)
> *   **<u>T</u>**ribal populations & **<u>T</u>**ransit camps
> *   **<u>M</u>**igrants
> *   **<u>A</u>**dolescents & children (Paediatric contacts)
> *   **<u>N</u>**etworks of close contacts (especially contacts of Drug-Resistant TB)

---

#### **Key Strategies and Implementation**
**1. Vulnerability Mapping:** 
The primary step involves mapping geographic areas and communities with a high burden of TB, low case-finding efforts, or high rates of HIV-TB and Drug-Resistant TB.

**2. Campaign Mode (Door-to-Door Screening):**
Systematic active TB screening is conducted in a campaign mode (e.g., 15-day intensive campaigns across the country).
*   **Personnel:** Health department workers, ASHAs, and TB supervisors make door-to-door visits to screen households for symptoms (cough > 2 weeks, fever, weight loss, night sweats).

**3. Mobile Diagnostic Vans:**
Deployment of *Mobile TB Diagnostic Vans (MTDVs)* equipped with X-ray facilities and Sputum Microscopy to offer immediate, on-the-spot diagnostic services at the doorstep in difficult-to-reach tribal and rural areas.

**4. Institutional & Community Screening:**
*   **Community:** Inviting individuals to mobile or fixed facilities for screening.
*   **Institutional:** Systematically performing active screening in congregate settings like shelters, refugee camps, workplaces, and health care facilities (Intensified Case Finding).

---

#### **Diagnostic Tools Used in ACF**
Once a presumptive TB case is identified during the active search, the following tools are utilized to confirm the diagnosis:
1.  **Rapid Molecular Diagnostic Tests:** CBNAAT (GeneXpert) or TrueNat. This is highly sensitive, provides results within 90 minutes, and simultaneously detects Rifampicin resistance.
2.  **Sputum Smear Microscopy:** Acid-Fast Bacilli (AFB) testing using Ziehl-Neelsen (ZN) staining or Light-Emitting Diode Fluorescence Microscopy (LED-FM). 
3.  **Chest Radiography (X-ray):** Used heavily in mobile vans as an initial supportive screening tool to detect lung infiltrates.

---

#### **Clinical Relevance**
By utilizing ACF, clinicians and public health workers shift the paradigm from *treatment* to *proactive prevention*. In vulnerable groups, such as uncontrolled diabetics or people living with HIV (PLHIV), active screening drastically reduces the mortality associated with advanced, disseminated TB or Undiagnosed Multi-Drug Resistant TB (MDR-TB).

> [!warning] Diagram Alert
> Flowchart depicting the cascade of Active Case Finding in Tuberculosis, starting from Vulnerability Mapping -> Door-to-Door Symptom Screening by ASHAs -> Sputum collection/Mobile X-ray -> Laboratory Diagnosis (CBNAAT/Microscopy) -> Initiation of DOTS Therapy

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
