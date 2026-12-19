---
status: pending
tags: []
subject: Pathology
topic: Yeast Infections
up: 296
---

# Candidiasis

### Etiology and Microbiology
Candidiasis is the most prevalent opportunistic fungal infection affecting humans. It is primarily caused by species of the genus *[[Candida Albicans|Candida]]*, which normally reside as harmless commensals in the skin, [[oral cavity]], [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and [[vagina]]. Infection typically occurs when there is a breach in the normal mucosal or cutaneous barriers or an alteration in the host's immune status.
*   **Most Common Pathogen:** *Candida albicans*
*   **Other Clinically Important Species:** *Candida glabrata*, *Candida tropicalis*, *Candida parapsilosis*, and *Candida krusei*.

*Candida* species are characterized by their ability to exhibit phenotypic switching, existing in multiple morphological forms:
1.  **Yeast form**: Small, thin-walled ovoid cells measuring 4–6 μm that reproduce by budding.
2.  **Pseudohyphae**: Chains of elongated budding yeast cells joined end-to-end at constrictions, simulating true hyphae. This is a crucial diagnostic clue.
3.  **True hyphae**: Non-constricted, septate filamentous structures (formed under specific conditions, such as reduced oxygen tension).

> [!warning] Diagram Alert
> microscopic appearance of candida showing budding yeast pseudohyphae and true hyphae

### Risk Factors and Predisposing Conditions
Infections generally arise in compromised hosts. Easy recall can be achieved using the mnemonic **CANDIDA**:
*   **C**atheters and implanted medical devices (provide surfaces for biofilm formation)
*   **A**ntibiotics (broad-spectrum agents destroy normal competing bacterial flora)
*   **N**eutropenia (e.g., following chemotherapy for acute leukemias)
*   **D**iabetes mellitus and debilitated states
*   **I**mmunosuppression (e.g., [[HIV  AIDS|HIV infection]], [[AIDS]])
*   **D**rug abuse (intravenous drug abusers are highly susceptible to Candida endocarditis)
*   **A**ltered physiological states (e.g., pregnancy, use of oral contraceptive pills altering vaginal flora)

### Pathogenesis and Virulence Factors
The ability of *Candida albicans* to cause disease depends on an interplay of structural and enzymatic [[Bacillus Anthracis#Virulence Factors|virulence factors]]:
*   **Adhesins**: Surface proteins that facilitate binding to host [[fibrinogen]], fibronectin, laminin, and [[Simple diffusion|epithelial cells]] or [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
*   **Enzymatic Degradation**:
    *   *Secreted aspartyl proteinases*: Degrade extracellular matrix proteins, promoting deep tissue invasion.
    *   *Catalases*: Enable the organism to resist oxidative killing by phagocytic cells.
*   **Biofilm formation**: A microbial community of yeast, filamentous forms, and extracellular matrix that forms on implanted medical devices. Biofilms significantly reduce the susceptibility of the organism to both host immune responses and antifungal drug therapy.

> [!warning] Diagram Alert
> flowchart depicting the pathogenesis and systemic spread of candidiasis

### Clinical Manifestations
Clinical presentations range from superficial mucosal infections to life-threatening systemic diseases.

#### 1. Superficial and Mucocutaneous Candidiasis
Occurs mostly in immunocompetent individuals with localized disruption of flora or minor immune suppression.
*   **Oral thrush**: Presents as grey-white, dirty-looking pseudomembranes on the oral mucosa (composed of matted organisms and inflammatory debris). Underlying mucosa is hyperemic. Common in newborns, asthmatic children on oral steroids, and HIV-positive patients.
*   **Candida esophagitis**: Extension of oral infection causing [[dysphagia]]; endoscopy reveals white plaques on the esophageal mucosa.
*   **Candida vaginitis**: Common in women who are diabetic, pregnant, or using oral contraceptives. Manifests as intense itching and a thick, curd-like vaginal discharge.
*   **Cutaneous forms**:
    *   *[[Intertrigo]]*: Infection in moist skin folds (armpits, webs of fingers/toes).
    *   *Diaper rash*: Perineal infection in infants due to a wet environment.
    *   *Paronychia* and *[[Onychomycosis]]*: Infection of the nail folds and nails.
    *   *Balanitis*: Infection of the penile skin.
    *   *Angular cheilitis* (perleche) and *Glossitis*.

#### 2. Invasive and Systemic Candidiasis
Results from blood-borne dissemination (candidemia) to various organs, usually in severely immunosuppressed or neutropenic patients. Can lead to [[shock]] and disseminated intravascular coagulation.
*   **Candida endocarditis**: The most common fungal endocarditis. Often occurs on [[Types of Porsthetic valves for heart#Prosthetic Heart Valves|prosthetic heart valves]] or the tricuspid valve in intravenous drug abusers.
*   **Renal abscesses**: Multiple microabscesses in the renal parenchyma.
*   **Hepatic abscesses** and **Myocardial abscesses**.
*   **Central Nervous System**: Brain microabscesses and meningitis.
*   **Endophthalmitis**: Potentially involving virtually any eye structure.

### Morphological and Histopathological Features
Pathological evaluation relies on identifying the characteristic fungal forms within tissues or exudates.

| Feature | Description |
| :--- | :--- |
| **Macroscopic Appearance** | Grey-white pseudomembranes on mucosal surfaces; punctate microabscesses in visceral organs. |
| **Microscopic Forms** | Mixture of budding yeast cells, elongated pseudohyphae, and septate true hyphae. |
| **Host Tissue Reaction** | Varies with immune status: may range from virtually no inflammation to robust suppurative exudates (neutrophil-rich microabscesses), or occasionally granulomas. |
| **Routine Staining** | Fungal elements can be seen on standard **Hematoxylin and eosin stain**, appearing basophilic/purple. |
| **Special Stains** | Readily visualized and highlighted black with **Gomori methenamine-silver stain** or bright magenta with **Periodic acid-Schiff stain**. |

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
