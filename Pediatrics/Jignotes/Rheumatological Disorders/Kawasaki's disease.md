---
status: pending
tags: []
subject: Pediatrics
topic: Rheumatological Disorders
up: 448
---

# Kawasaki's disease

### Epidemiology and Pathogenesis
*   **Definition**: [[Kawasaki disease]] (KD) is an acute febrile mucocutaneous lymph node syndrome that presents as a necrotizing vasculitis predominantly affecting medium-sized muscular arteries, particularly the coronary arteries.
*   **Demographics**: It mainly affects infants and young children, with 80% of cases occurring in children younger than 5 years. The peak age of onset is 1 year, and it is more common in boys. 
*   **Significance**: It is the most common cause of multisystem vasculitis in childhood and has replaced [[acute rheumatic fever]] as the leading cause of acquired heart disease in developed nations and India. 

### Clinical Features & Diagnostic Criteria
The diagnosis of Kawasaki disease is clinical and relies on the recognition of a temporal sequence of characteristic findings, as there is no specific laboratory test. 

> [!warning] Diagram Alert
> Flowchart illustrating the temporal sequence of Kawasaki disease phases: Acute (Fever, rash, oral changes), Subacute (Desquamation, thrombocytosis), and Convalescent (Beau lines, resolution)

**Mnemonic for Diagnostic Criteria:** **CRASH** and **Burn**
*   **C** - **C**onjunctivitis
*   **R** - **R**ash
*   **A** - **A**denopathy
*   **S** - **S**trawberry tongue / Mucosal changes
*   **H** - **H**ands and feet changes
*   **Burn** - **Fever** lasting $\ge$ 5 days

To make a definite diagnosis, a patient must have **[[Fever]] for at least 5 days** AND at least **4 out of the 5** following principal signs:
1.  **Bilateral nonpurulent conjunctival injection**: Redness of the eyes without exudate.
2.  **Oral mucosal inflammation**: Characterized by red cracked lips, strawberry tongue, and diffuse erythema of the oropharynx.
3.  **Peripheral Extremity Changes**: 
    *   *Acute phase:* Erythema and [[edema]] (induration) of the palms and soles.
    *   *Subacute phase:* Periungual desquamation (peeling around the nails) and peeling of peripheral skin.
4.  **Polymorphous rash**: The rash can be maculopapular, erythema multiforme-like, or scarlatiniform.
5.  **Cervical lymphadenopathy**: Usually unilateral and measuring $\ge$ 1.5 cm.

### Additional Clinical Findings
These features are not part of the formal diagnostic criteria but strongly support the diagnosis:
*   **Neurological/Behavioral**: Extreme irritability, which is a very common early clue, especially in infants. Aseptic meningitis can also occur.
*   **Skin/Nails**: Early perianal desquamation. Reactivation of the BCG scar (erythema and induration). Beau lines (transverse grooves on nails) may appear during the convalescent phase.
*   **Gastrointestinal/Hepatic**: Hydrops of the gallbladder, [[diarrhoea]], and [[jaundice]].
*   **Musculoskeletal**: Chronic symmetrical [[arthritis]] or arthralgia affecting knees, hips, and ankles.
*   **Genitourinary**: Sterile pyuria (which may lead to a misdiagnosis of a urinary tract infection) and [[urethritis]].

### Investigations
*   **Blood Tests**:
    *   Complete Blood Count: Shows leucocytosis and marked thrombocytosis (platelet counts rise significantly in the second week of illness).
    *   Inflammatory Markers: Greatly elevated ESR (ESR) and [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP).
*   **Urine Analysis**: Routine urinalysis reveals sterile pyuria.
*   **Imaging**: 
    *   **Two-dimensional echocardiography (2-D Echo)** is the most critical investigation and must be performed to detect and monitor for coronary artery aneurysms.

### Complications
*   **Coronary artery aneurysms**: The most feared complication. Develops in 15-25% of untreated children within 4-6 weeks of disease onset. Appropriate treatment reduces this risk to 3-5%.
*   **Cardiac Events**: Aneurysms can lead to intraluminal thrombus, [[Myocardial Infarction)|myocardial infarction]], [[myocarditis]], [[pericarditis]], and rarely, [[sudden cardiac death]].

### Management
Early recognition and initiation of treatment are vital to prevent long-term cardiac damage. 

| Phase/Target | Drug | Dose & Duration | Rationale |
| :--- | :--- | :--- | :--- |
| **First-line (Acute Phase)** | **[[Immunoglobulins\|Intravenous immunoglobulin]] (IVIG)** | 2 g/kg as a single dose over 8-12 hours. | Rapidly reduces inflammation and cuts the incidence of coronary artery aneurysms by 70% if given within the first 10 days. |
| **First-line (Acute Phase)** | **[[Aspirin#Aspirin\|Aspirin]]** | 30-80 mg/kg/day in 4 divided doses. (Or 30-50 mg/kg depending on regional protocols). | Used for its potent anti-inflammatory effects. Given until the child becomes afebrile. |
| **Maintenance (Subacute Phase)** | **Aspirin** | 3-5 mg/kg/day. | Used for its antiplatelet effect. Continued for 4-6 weeks until ESR and platelet count normalize, unless coronary abnormalities are detected. |

*   **Refractory Cases**: About 10-20% of patients do not respond to the initial dose of IVIG. These patients require a second dose of IVIG, [[infliximab]], or systemic [[Topical and Systemic Corticosteroids|corticosteroids]]. 
*   **Persistent Aneurysms**: Patients who develop persistent coronary artery aneurysms may require [[dipyridamole]] and prolonged antiplatelet therapy.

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
