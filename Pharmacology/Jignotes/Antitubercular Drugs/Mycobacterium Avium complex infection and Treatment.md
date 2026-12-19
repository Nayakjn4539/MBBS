---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1048
---

# Mycobacterium Avium complex infection and Treatment

### Mycobacterium Avium Complex (MAC) Infection

Mycobacterium avium complex (MAC) refers to a group of opportunistic nontuberculous mycobacteria (NTM) that includes *Mycobacterium avium*, *Mycobacterium intracellulare*, and *Mycobacterium chimaera*. These organisms are ubiquitous in the environment (water, food, soil) and represent a major cause of morbidity and mortality in severely immunocompromised patients. 

#### Pathophysiology and Risk Factors
*   **Target Population:** MAC predominantly affects individuals with profound defects in [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]]. It is a hallmark opportunistic infection in HIV/AIDS patients.
*   **CD4 Threshold:** Infection typically disseminates when the Antiretroviral Drugs drops below **50 cells/µL** in the presence of a high HIV-RNA viral load.
*   **Transmission:** Generally acquired via ingestion or inhalation from environmental sources. Human-to-human transmission is extremely rare.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of MAC from environmental exposure to dissemination in a host with CD4 < 50 cells/uL, detailing major organs affected.

#### Clinical Manifestations
The clinical presentation heavily depends on the patient's immune status and whether they are currently receiving antiretroviral therapy (ART).

1.  **Disseminated MAC (Typical in untreated HIV/AIDS):**
    *   High, spiking fever and profound night sweats.
    *   Significant weight loss and anorexia.
    *   Chronic, watery diarrhea.
    *   **Laboratory findings:** Severe [[Definition and Classification of Anemia|anemia]] and elevated serum alkaline phosphatase (reflecting hepatic/bone marrow infiltration).
2.  **Focal Disease (Typical in patients on ART):**
    *   Localized lymphadenopathy (e.g., cervical or mesenteric nodes).
    *   Infections Of Bone and pneumonitis.
    *   [[Pericarditis]].
    *   Skin abscesses or soft-tissue abscesses.
    *   Central nervous system infection or genital ulcers.

#### Diagnosis
Diagnosis requires a compatible clinical picture coupled with the isolation of MAC from normally sterile sites.
*   **Primary Specimens:** Blood cultures, bone marrow aspirate, lymph node biopsy, or [[cerebrospinal fluid]].
*   *Note:* Isolation of MAC from non-sterile sites (like sputum or stool) may merely indicate colonization and does not automatically confirm invasive infection, especially in the absence of clinical symptoms.

---

### Pharmacotherapy for MAC Infection

Treatment of MAC requires a prolonged, multi-drug regimen to ensure bacterial clearance and prevent the emergence of drug-resistant strains. Single-agent therapy is strictly contraindicated.

**Mnemonic for First-Line MAC Treatment:** **"MAC"**
*   **M**acrolide ([[Clarithromycin]] or [[Azithromycin]])
*   **A**ntimycobacterial Rifamycin ([[Rifampin]] or Rifabutin)
*   **C**ompanion drug ([[Ethambutol]])

#### 1. First-Line Agents
| Drug Class | Specific Agents | Clinical Pearls & Considerations |
| :--- | :--- | :--- |
| **Macrolides** | Clarithromycin, Azithromycin | Forms the backbone of therapy. Clarithromycin has a lower minimum inhibitory concentration (MIC), but Azithromycin is often equally efficacious due to higher tissue/intracellular penetration and a longer half-life. |
| **Rifamycins** | Rifampin, Rifabutin | Important for sterilizing the infection. **Crucial HIV Note:** Rifampin strongly induces cytochrome P450 enzymes (CYP3A4), which significantly lowers blood levels of [[protease inhibitors]] (PIs) and nonnucleoside reverse transcriptase inhibitors (NNRTIs). **Rifabutin** is the required substitute in patients on ART. |
| **First-Line Companion** | Ethambutol | Added to protect the companion drugs from developing resistance. Its microbial kill against disseminated MAC is optimized by the Cmax/MIC ratio. |

#### 2. Alternative & Second-Line Agents
Used in cases of drug intolerance, severe/refractory disease, or known macrolide resistance.
*   **[[Aminoglycosides]]:** [[Amikacin]] or [[Streptomycin]] (typically reserved for severe, rapidly progressive, or disseminated disease).
*   **[[Fluroquinolones|Fluoroquinolones]]:** [[Moxifloxacin]] or [[Levofloxacin]].
*   **Other Agents:** [[Clofazimine]], [[Linezolid]], [[Cycloserine]], and occasionally Bedaquiline.

#### Treatment Duration
*   Therapy is chronic and must be continued for at least **12 months**.
*   In HIV patients, treatment can only be discontinued if the patient has completed at least 12 months of MAC therapy, remains asymptomatic for MAC, and has a sustained recovery of their CD4 count (> 100 cells/µL for at least 6 months) secondary to effective antiretroviral therapy.

---

### Prophylaxis Against MAC

Primary prophylaxis is indicated to prevent the initial development of MAC in high-risk patients. 

*   **Indication:** HIV/AIDS patients with a CD4 count < 50 cells/µL.
*   **Preferred Regimen:**
    *   Azithromycin (1200 mg once weekly) OR
    *   Clarithromycin (500 mg twice daily).
*   **Alternative Regimen:**
    *   Rifabutin (300 mg once daily) – Must carefully monitor for drug interactions, gastrointestinal intolerance, granulocytopenia, and [[Anterior Uveitis|uveitis]].
*   **Discontinuation of Prophylaxis:** Primary prophylaxis can be safely halted once ART restores the CD4 count to > 100 cells/µL for a sustained period (typically > 3 months).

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
