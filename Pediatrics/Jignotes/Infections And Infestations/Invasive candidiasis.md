---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 230
---

### Invasive Candidiasis

**Etiology and Pathogenesis**
*   **Organisms**: Invasive candidiasis is most commonly caused by *[[Candida albicans]]*, a normal commensal yeast of the skin, gastrointestinal tract, and mucous membranes that becomes an opportunistic pathogen under specific conditions. Other non-albicans species, such as *Candida glabrata*, are also implicated in serious systemic infections.
*   **Pathophysiology**: Pathogenesis involves the transition of *Candida species* from colonization to tissue invasion, followed by hematogenous dissemination (candidemia). This occurs when normal host mucosal barriers are breached or when systemic immunity is impaired, allowing the pathogen to seed multiple organ systems, including the heart, lungs, and central nervous system.

**Risk Factors**
A helpful mnemonic to remember the predisposing risk factors for invasive candidiasis is **CANDIDA**:
*   **C** - **Central venous catheters** and prosthetic valves are prime sites for fungal biofilms.
*   **A** - **Antibiotic therapy** (prolonged and intensive use of broad-spectrum antimicrobials) disrupts normal flora.
*   **N** - **Nutrition**: Prolonged parenteral nutrition and chronic debilitating conditions like severe [[Immunization during illness#Malnutrition|malnutrition]].
*   **D** - **[[Diabetes mellitus]]** and metabolic dysregulation.
*   **I** - **[[Immunization during illness#Immunocompromised States|Immunocompromised states]]**: Includes human immunodeficiency virus infection (AIDS) and primary immunodeficiencies like severe combined immune deficiency (SCID).
*   **D** - **Drugs**: Prolonged steroid administration and [[immunosuppressive therapy]].
*   **A** - **Abuse**: Intravenous drug abuse increases the risk of fungal endocarditis.

**Clinical Manifestations**
The clinical spectrum of [[systemic candidiasis]] varies depending on the primary site of deep-seated infection:
*   **Healthcare-Associated Candidemia**: Presents as persistent fever unresponsive to empirical broad-spectrum antibiotics in a hospitalized child, often progressing to severe sepsis and shock.
*   **Fungal Endocarditis**: Typically occurs in the setting of chronic hospitalization with indwelling catheters. It produces extremely large, friable fungal vegetations on the heart valves, resulting in a high incidence of systemic [[embolism]] and high mortality despite intensive therapy.
*   **Disseminated Candidiasis**: Can cause severe pulmonary candidiasis (presenting as persistent pneumonia with nodules and cavitatory lesions), hepatic involvement, and CNS dissemination. 
*   **Esophageal Candidiasis**: Common in older children with advanced [[HIV  AIDS|HIV infection]], characterized by severe retrosternal pain and [[dysphagia]] due to extensive mucosal invasion.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of invasive candidiasis from local mucosal colonization to bloodstream dissemination (candidemia) and target organ infection

**Diagnosis**
*   **Methods for detection of bacteraemia**: The gold standard for identifying candidemia. Three sets of cultures should be drawn. Culturing also allows for speciation, which is critical for guiding targeted antifungal therapy.
*   **Microscopy**: A [[KOH mount]] from accessible deep tissue biopsies or fluids will reveal characteristic budding yeasts and pseudohyphae.
*   **Imaging**: Echocardiography is essential to rule out valvular vegetations suggestive of fungal endocarditis. Computerized tomography (CT) or [[ultrasonography]] may be utilized to assess for metastatic microabscesses in the liver, spleen, or lungs.

**Management and Treatment**

*General Measures*
*   **Source Control**: Immediate removal of infected central venous lines, indwelling catheters, and potentially infected prosthetic devices is mandatory to clear the primary source of the fungemia. 
*   **Surgical Intervention**: Excision of large fungal vegetations or valve replacement is often necessary in cases of fungal endocarditis accompanied by severe [[heart failure]] or a suboptimal response to antifungal agents.

*Pharmacotherapy*
Table: Specific Antifungal Agents utilized in Invasive Candidiasis

| Drug | Dosage and Administration | Adverse Effects and Clinical Notes |
| :--- | :--- | :--- |
| **[[Amphotericin\|Liposomal Amphotericin B]]** | 3-5 mg/kg/dose IV infused over 2 hours in 5% dextrose (q 24 hr) | Drug of choice for severe systemic infections. Watch for fever, flushing, chills, nausea, headache, and shortness of breath. |
| **[[Caspofungin]]** | *<3 months*: 25 mg/m2/dose (max 50 mg) once daily. <br> *Older children*: 70 mg/m2 IV on day 1, followed by 50 mg/m2 IV once daily (max 70 mg) | Elevated transaminases, diarrhea, vomiting, flu-like symptoms. Must be used cautiously in patients with underlying [[Chronic Liver Disease\|liver disease]]. |
| **[[Fluconazole]]** | Dosages vary by severity. Suppressive/maintenance: 5-10 mg/kg/day PO (max 800 mg/day) | Useful for susceptible strains and step-down therapy. Can cause abdominal pain, somnolence, [[Drug Induced Thrombocytopenia\|thrombocytopenia]], and [[Alcohol Toxicity\|hepatotoxicity]]. |
| **[[Flucytosine]]** | 50-150 mg/kg/day PO (q 6 hr) | Used as a synergistic adjunct; must **never** be used as monotherapy due to rapid resistance development. |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
