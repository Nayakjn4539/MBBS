---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 239
---

# Describe the various strategies used in national vector

# **National Vector Borne Disease Control Programme (NVBDCP) Strategies**

The National Vector Borne Disease Control Programme (NVBDCP) is the nodal agency for the prevention and control of major vector-borne diseases in India, implemented under the overall umbrella of the National Health Mission (NHM). 

Before diving into the strategies, here is a quick look at the six diseases covered under this umbrella:

| **Disease** | **Main Vector** |
| :--- | :--- |
| **Malaria** | Female *Anopheles* mosquito |
| **Lymphatic Filariasis** | *Culex quinquefasciatus* (*C. fatigans*) |
| **Dengue** | *Aedes aegypti* |
| **Kala-azar** | Sandfly (*Phlebotomus argentipes*) |
| **Japanese Encephalitis (JE)** | *Culex tritaeniorhynchus* |
| **Chikungunya** | *Aedes aegypti* |
*(Source data combined from,,)*

> **💡 Mnemonic to remember the 6 diseases under NVBDCP:**
> "**M**y **F**at **D**og **K**nows **J**apanese **C**ooking"
> **M**alaria, **F**ilariasis, **D**engue, **K**ala-azar, **J**E, **C**hikungunya

> [!warning] Diagram Alert
> A flowchart depicting the 3-pronged strategy of NVBDCP branching into Disease Management, Integrated Vector Management, and Supportive Interventions

To effectively combat the complex transmission cycles of these diseases, the NVBDCP employs a **<u>three-pronged strategy</u>**:

### **1. Disease Management**
This prong focuses heavily on the human host to minimize morbidity, prevent mortality, and cut down the reservoir of infection in the community.
*   **Early Case Detection and Complete Treatment (EDPT):** Active and passive surveillance to detect cases early, accompanied by prompt and complete radical treatment. 
*   **Strengthening Referral Services:** Ensuring that severe or complicated cases (e.g., Cerebral Malaria, Dengue Hemorrhagic Fever) are quickly referred to appropriate secondary or tertiary care facilities.
*   **Epidemic Preparedness and Rapid Response:** Maintaining a high level of vigilance to detect early warning signals of outbreaks and deploying Rapid Response Teams (RRTs) to contain the spread.

### **2. Integrated Vector Management (IVM)**
Since transmission depends on the frequency of man-vector contact, IVM targets transmission risk reduction through a combination of tailored interventions:
*   **Indoor Residual Spraying (IRS):** Applied selectively in designated high-risk rural areas to kill adult mosquitoes resting on walls.
*   **Insecticide-Treated Bed-Nets (ITNs) / Long-Lasting Insecticidal Nets (LLINs):** Distributed heavily in endemic zones to provide personal protection and kill mosquitoes upon contact.
*   **Anti-Larval Measures:** Primarily focused on urban areas where IRS is less feasible, utilizing chemical larvicides.
*   **Biological Control:** Introduction of larvivorous fish (like *Gambusia* and *Guppy*) in specific water bodies.
*   **Source Reduction & Environmental Engineering:** Eliminating breeding sites via minor environmental engineering (e.g., filling ditches, ensuring proper drainage) and community-driven source reduction.

### **3. Supportive Interventions**
This component ensures the sustainability and widespread acceptance of the medical and entomological strategies:
*   **Behaviour Change Communication (BCC):** Educating the community to modify habits (e.g., eliminating stagnant water, accepting IRS, using bed-nets) and seeking timely medical help.
*   **Public-Private Partnership (PPP) & Inter-sectoral Convergence:** Collaborating with private practitioners, NGOs, and non-health sectors (like urban development, water, and sanitation) for a holistic approach.
*   **Human Resource Development:** Capacity building through regular training of medical officers, multipurpose health workers, and ASHAs.
*   **Operational Research:** Conducting targeted studies on critical field challenges, particularly tracking *drug resistance* in parasites and *insecticide susceptibility* in vectors.
*   **Monitoring and Evaluation (M&E):** Using a web-based Management Information System (MIS) and periodic field reviews to track progress.
*   **Disease-Specific Prophylaxis/Immunization:** 
    *   Annual *Mass Drug Administration (MDA)* for Lymphatic Filariasis.
    *   *Vaccination* campaigns against Japanese Encephalitis in endemic districts.

---

**🩺 Clinical Relevance:**
Understanding these strategies is vital for a primary care physician. If a patient presents with a fever of unknown origin in an endemic area, early diagnosis using tools supplied by the NVBDCP (like Rapid Diagnostic Tests for Malaria or Dengue NS1 Ag kits) dictates the exact clinical pathway. Furthermore, recognizing *drug resistance* (tracked via NVBDCP's operational research) guides the shift from failing drugs (like Chloroquine in certain *P. falciparum* zones) to Artemisinin-based Combination Therapy (ACT), directly impacting patient survival and preventing complications.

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
