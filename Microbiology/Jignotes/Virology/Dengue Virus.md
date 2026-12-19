---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 222
---

# Dengue Virus

### Classification and Morphology
*   **Family:** Flaviviridae
*   **Genus:** [[Dengue|Flavivirus]]
*   **Genome:** Positive-sense, single-stranded RNA (ssRNA).
*   **Structure:** Enveloped virus with an icosahedral nucleocapsid.
*   **Serotypes:** There are four classic serotypes (DEN-1, DEN-2, DEN-3, and DEN-4). A fifth serotype, DEN-5, was recently discovered in Bangkok in 2013.

### Epidemiology and Transmission
*   **Geographical Distribution:** Widely distributed globally, particularly in tropical and subtropical regions (e.g., Southeast Asia, India).
*   **Principal Vector:** [[Medical Entomology Mosquitoes|Aedes aegypti]] mosquito. It is a day-biting, nervous feeder (bites multiple people repeatedly to complete one blood meal), making it a highly efficient vector. It predominantly resides in domestic environments.
*   **Secondary Vector:** Aedes albopictus. Found in peripheral urban areas. It is an aggressive and concordant feeder (completes its blood meal in one go), making it a less efficient vector than *A. aegypti*.
*   **Transmission Cycle:** Follows a strict Man-Mosquito-Man cycle. Unlike many other arboviral infections where humans are incidental dead-end hosts, humans play an active role in the transmission and maintenance cycle of the Dengue virus.

### Clinical Manifestations
Following an incubation period, the clinical course of Dengue infection can range from a mild fever to severe, life-threatening hemorrhagic disease. 

**1. Classic Dengue Fever (Break-bone Fever)**
Typically a self-limiting acute febrile illness characterized by:
*   High-grade, continuous fever
*   Severe frontal headache and retro-orbital pain
*   Muscle and joint pains (myalgia and arthralgia)
*   Loss of appetite, nausea, and vomiting
*   Maculopapular rash and lymphadenopathy

**2. Dengue Hemorrhagic Fever (DHF)**
Occurs more commonly in infants, young children, or individuals experiencing a secondary infection with a different dengue serotype. This severity is mediated by a phenomenon known as Antibody-dependent enhancement (ADE). It is characterized by:
*   High-grade continuous fever
*   Hepatomegaly
*   **Bleeding tendencies:** Positive tourniquet test (>20 petechial spots per square inch area in the cubital fossa), and spontaneous bleeding from the skin, nose, mouth, and gums.
*   **Laboratory Hallmarks:** 
    *   Severe [[Drug Induced Thrombocytopenia|thrombocytopenia]] (Platelet count < 1 Lakh/mm³)
    *   Raised hematocrit (packed cell volume increased by >20%) indicating significant plasma leakage.

**3. Dengue Shock Syndrome (DSS)**
Patients exhibit all the criteria of DHF, alongside profound circulatory failure and shock:
*   Rapid and weak pulse
*   Narrow pulse pressure (< 20 mm Hg) or profound [[Postural Hypotension|hypotension]]
*   Cold and clammy skin
*   Restlessness and lethargy

### WHO 2009 Classification
To better guide clinical management, the [[World Health Organization#World Health Organization|World Health Organization]] established a severity-based classification system:

| Classification | Clinical & Laboratory Criteria |
| :--- | :--- |
| **Probable Dengue (without warning signs)** | Live in/travel to endemic area + Fever + 2 of the following: Nausea/vomiting, rash, aches and pains, positive tourniquet test, [[leukopenia]]. |
| **Dengue with Warning Signs** | Dengue criteria plus at least one: Abdominal pain/tenderness, persistent vomiting, clinical fluid accumulation (e.g., pleural effusion), mucosal bleed, lethargy/restlessness, liver enlargement > 2 cm, rising hematocrit concurrent with rapid decrease in platelet count. |
| **Severe Dengue** | Requires 1 or more of the following: <br>1. **Severe plasma leakage** leading to shock (DSS) or fluid accumulation with respiratory distress. <br>2. **Severe bleeding** evaluated by clinician. <br>3. **Severe organ involvement** (Liver AST/ALT >= 1000, impaired consciousness/CNS involvement, heart failure). |

*Mnemonic to remember Dengue Warning Signs:*
**"A PLUMBER"**
*   **A**bdominal pain/tenderness
*   **P**ersistent vomiting
*   **L**ethargy or restlessness
*   **U**ltrasound finding of fluid accumulation (pleural effusion/ascites)
*   **M**ucosal bleeding
*   **B**ig liver (Hepatomegaly > 2 cm)
*   **E**levated hematocrit with **R**apid platelet drop

### Laboratory Diagnosis
> [!warning] Diagram Alert
> flowchart showing the timeline of dengue laboratory markers including viremia, NS1 antigen, IgM, and IgG over the course of the infection

*   **Antigen Detection:** Detection of NS1 antigen (Non-structural protein 1) in the serum. Both [[Enzyme-Linked Immunosorbent Assay|ELISA]] and Immunochromatographic test (ICT) formats are widely used. 
    *   *Advantage:* Becomes detectable from day 1 of fever and remains positive for up to 18 days. Highly specific for separating from other Flaviviruses and identifying active infection.
*   **Antibody Detection (Serology):** 
    *   **IgM antibodies:** Detected using MAC ELISA (IgM antibody capture ELISA). Appears after 4 days of infection and lasts for up to 3 months.
    *   **IgG antibodies:** Appears later (after 2 weeks) and persists for years. A fourfold rise in IgG titer in paired sera (acute and convalescent) is highly significant for diagnosis.
*   **Molecular Methods:** Real-time RT-PCR (Reverse transcriptase PCR) is the most sensitive and specific assay. It detects viral RNA, quantifies the viral load in the blood, and can identify the specific Dengue serotype.
*   **Virus Isolation:** The virus can be isolated from blood collected during the early febrile phase (1-5 days) by inoculating it into a mosquito cell line or mice.

### Treatment
*   There is no specific antiviral therapy available for Dengue.
*   Treatment is primarily symptomatic and supportive:
    *   Aggressive replacement of plasma losses with intravenous fluids to prevent or manage shock.
    *   Correction of electrolyte and metabolic disturbances.
    *   Platelet transfusion is indicated if the platelet count drops dangerously low or if there is active bleeding.
    *   *Caution:* Avoid aspirin and NSAIDs, as they can exacerbate bleeding tendencies and increase the risk of [[Reye syndrome]] in children. Use acetaminophen for fever.

### Prevention and Control
*   **Vector Control:** The cornerstone of prevention. Involves the elimination of breeding sites (stagnant water in pots, tires, coolers) to drastically reduce the Aedes aegypti mosquito population.
*   **Personal Prophylaxis:** Use of insect repellents, long-sleeved clothing, and bed nets.
*   **Vaccines:** A live-attenuated tetravalent vaccine based on a chimeric yellow fever-dengue virus (CYD-TDV) has been developed and approved in several countries, aiming to cover all four main serotypes.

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
