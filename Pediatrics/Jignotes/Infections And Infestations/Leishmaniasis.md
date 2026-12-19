---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 235
---


# Leishmaniasis (Kala Azar / Visceral Leishmaniasis)

### Etiology and Epidemiology
*   **Causative Agent:** Caused by the intracellular protozoa known as *[[Leishmania donovani]]*, which belongs to the trypanosomatidae family. 
*   **Vector:** Transmitted by the bite of the female sandfly (*[[Leishmaniasis|Phlebotomus argentipes]]*).
*   **Reservoir:** It is a nonzoonotic vector-borne disease in the Indian subcontinent (man is the sole reservoir), whereas dogs act as reservoirs for visceral forms in other parts of the world.
*   **Endemicity (India):** Highly endemic in Bihar (accounts for 90% of cases), West Bengal, Jharkhand, Uttar Pradesh, and North-Eastern states. 
*   **Host Factors:** Peak age of presentation is 5-9 years. It predominantly affects the poorest socioeconomic groups.
*   **Incubation Period:** Typically 6-9 days, but can be highly variable (weeks to months).

### Pathogenesis
The parasite exists in two morphological forms:
1.  **Promastigote (Flagellate form):** The infective stage found in the gut and mouth of the sandfly.
2.  **Amastigote (Non-flagellate form):** Also known as **Leishmania Donovani bodies** (LD bodies). Found intracellularly in the human host.

*Pathological Sequence:*
Infected sandfly bites the human host $\rightarrow$ Inoculates the promastigote form $\rightarrow$ Promastigotes are engulfed by host [[macrophages]] $\rightarrow$ Transform into the amastigote form inside macrophages $\rightarrow$ Amastigotes multiply and rupture the cell $\rightarrow$ Disseminate hematogenously to infect more macrophages in the reticuloendothelial system (liver, spleen, and bone marrow).

> [!warning] Diagram Alert
> Flowchart depicting the life cycle of leishmania donovani transitioning from promastigote in the sandfly vector to amastigote replicating inside human macrophages

### Clinical Features
The onset is usually chronic. The classic presentation includes a triad of prolonged irregular fever, huge splenomegaly, and significant weight loss. 

*   **Fever:** High-grade, intermittent, and prolonged irregular fever.
*   **Organomegaly:** 
    *   Marked, huge, firm, and nontender **splenomegaly** (becomes highly prominent around 6 months after the onset).
    *   **Hepatomegaly** (mild to moderate).
*   **Systemic Signs:** Severe emaciation, significant weight loss, and severe pallor/[[Definition and Classification of Anemia|anemia]] (which may progress to heart failure). 
*   **Cutaneous Signs:** Darkening of the skin (hyperpigmentation), which gives the disease its classic name "Kala Azar" (Black Fever).
*   **Signs of Pancytopenia:** 
    *   Bleeding diathesis (e.g., epistaxis, petechiae) due to [[Drug Induced Thrombocytopenia|thrombocytopenia]].
    *   Features of secondary infections (e.g., pneumonia) due to [[leukopenia]].
*   **Late Features:** Edema and jaundice may develop in advanced stages.

> **Mnemonic for Clinical Features of Visceral Leishmaniasis: KALA AZAR**
> *   **K** - **K**achexia (Severe emaciation and weight loss)
> *   **A** - **A**nemia (Severe pallor, can lead to heart failure)
> *   **L** - **L**iver and spleen enlargement (Massive [[Chronic Liver Disease|hepatosplenomegaly]])
> *   **A** - **A**sthenia / Agranulocytosis (Weakness and pancytopenia)
> *   **A** - **A**shy / Darkening of skin (Kala = Black)
> *   **Z** - **Z**ero response to standard antibiotics (Prolonged irregular fever)
> *   **A** - **A**rthropod vector (*Phlebotomus argentipes*)
> *   **R** - **R**k39 dipstick for rapid diagnosis

### Laboratory Diagnosis
Diagnosis is established by combining direct parasitic demonstration, serology, and indirect hematological evidence.

**1. Demonstration of Parasites (Gold Standard):**
Identification of intracellular **Leishmania Donovani bodies** (amastigotes) in tissue aspirates:
*   **Splenic puncture:** Highest sensitivity, but carries a significant risk of hemorrhage.
*   **Bone marrow aspiration / Sternal puncture:** Safer, highly reliable, and commonly preferred.
*   **Peripheral smear:** Thick film stained examination (low sensitivity).

**2. Serodiagnosis:**
*   **rK39 ICT (Antigen Dipstick):** The best diagnostic tool for remote/endemic areas. It is easy, cheap, rapid (results in 20 minutes), and has high sensitivity (93%) and specificity (95%).
*   **Antibody Detection:** [[Enzyme-Linked Immunosorbent Assay|ELISA]] and Indirect Fluorescent Antibody Test (IFAT).
*   **Molecular Diagnosis:** Detection of Leishmania DNA using [[Molecular Diagnostics|Polymerase chain reaction]] (highly specific but costly).

**3. Indirect Evidence:**
*   **Complete Blood Count:** Reveals pancytopenia (anemia, leukopenia, and thrombocytopenia). 
*   **Differential Count:** Relative lymphocytosis and eosinopenia.
*   **Erythrocyte Sedimentation Rate (ESR):** Markedly increased.
*   **Biochemical:** Hyperglobulinemia and elevated SGPT.
*   **Leukocyte to Erythrocyte ratio:** Highly altered to 1:2000 (Normal is 1:750).

### Management
Treatment involves specific anti-leishmanial medical therapy along with supportive care (nutritional support and blood component therapy for severe pancytopenia). 

**Pharmacological Therapy:**

| Drug | Dosage | Remarks |
| :--- | :--- | :--- |
| **[[Amphotericin B]]** (Current Drug of Choice) | 1 mg/kg IV infusion on alternate days for 30 days | Standard therapy; requires long schedule and has nephrotoxic side effects. |
| **Lipid formulation Amphotericin B** | 2.4 mg/kg/day IV for 7 days | Highly effective "wonder drug"; shorter hospital stay and fewer side effects, but costly. |
| **[[Miltefosine]]** | 2.5 mg/kg/day orally for 28 days | Newer oral agent. Easy administration but has a long half-life (>5 days) making rapid resistance a major concern. |
| **[[Sodium stibogluconate]]** (SSG) | 20 mg/kg/day IM or IV for 30 days | First-line drug in the past; no longer preferred due to high rates of clinical resistance. |
| **Pentamidine** | 4 mg/kg/day IM or slow IV infusion (daily for 12–15 doses) | Alternative agent. Side effects include breathlessness, tachycardia, dizziness, and vomiting. |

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
