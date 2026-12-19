---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 223
---

# Diphtheria

### Aetiology and Pathogenesis
Diphtheria is a serious, potentially lethal infection caused by [[Corynebacterium diphtheriae]], which is also known as the Klebs-Löeffler bacillus.
*   **Organism Characteristics:** It is an aerobic, polymorphic, gram-positive bacillus.
*   **Pathogenesis:** The primary disease-causing potential lies in the exotoxin produced by the bacillus, which causes both local tissue necrosis and systemic toxicity.
*   **Biotypes:** There are three recognized biotypes of the bacillus with varying degrees of virulence and disease-causing capabilities: *mitis*, *intermedius*, and *gravis*.

### Clinical Features
The incidence of diphtheria has declined significantly due to widespread immunization, but early diagnosis remains critical due to its lethal potential.
*   **General Appearance:** The patient typically appears highly ill and toxic.
*   **Throat Examination:** Characterized by exudative tonsillopharyngitis with the formation of a thick, gray pseudomembrane over the tonsils. 
*   **Membrane Extension:** This gray membrane may extend beyond the tonsils to involve the palate, [[pharynx]], and occasionally the [[larynx]].
*   **Bleeding:** A hallmark sign is that any attempt to scrape or remove the membrane leads to bleeding.
*   **Lymph Nodes:** Cervical lymphadenopathy (enlargement of the neck lymph nodes) is a very common finding, sometimes leading to a "bull neck" appearance.

> [!warning] Diagram Alert
> Illustration of the oral cavity showing exudative tonsillopharyngitis with the characteristic thick gray pseudomembrane over the tonsils and uvula, demonstrating potential airway compromise

### Differential Diagnosis
The clinical presentation of diphtheria can mimic several other respiratory and throat infections. The primary differential diagnoses include:
*   Viral tonsillopharyngitis
*   Streptococcal tonsillopharyngitis
*   Vincent's angina
*   [[Acute epiglottitis]]

### Complications
The exotoxin can disseminate systemically, leading to severe organ-specific complications:
*   **Respiratory:** Severe airway obstruction requiring immediate intervention.
*   **Cardiac:** Diphtheritic myocarditis (occasionally noted, especially in endemic regions like South Asia).
*   **Nervous System:** Neurological complications and neuropathies.

### Diagnosis
*   **Clinical Suspicion:** Strong clinical suspicion is sufficient to warrant immediate treatment with diphtheria antitoxin; therapy must *not* be delayed while awaiting microbiological confirmation.
*   **Laboratory Confirmation:** Confirmed by taking a throat swab for Albert staining and bacterial culture to identify the causative gram-positive bacillus.

### Management and Treatment

#### 1. Antitoxin Therapy
*   **Antidiphtheritic serum (ADS):** This is the absolute mainstay of treatment, aimed at neutralizing the circulating toxin rapidly.
*   **Administration:** It should be administered as early as possible via the intravenous route (IV) or intramuscular route (IM).
*   **Precautions:** A skin sensitivity test must be performed prior to administration to check for hypersensitivity.
*   **Dosage:** The dose of ADS is determined by the specific site and extent of the infection.

#### 2. Antibiotic Therapy
Antibiotics are given to eradicate the organism, halt further toxin production, and prevent transmission.
*   **Drug of Choice:** [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]].
*   **Regimen:** Aqueous crystalline penicillin G administered at a dose of 100,000–150,000 units/kg/day. 
*   **Alternative:** [[Erythromycin]] can be given as a suitable alternative.
*   **Duration:** Antibiotics should be continued for 14 days or until the throat culture returns negative.

#### 3. Supportive Care
*   Isolation of the patient to prevent droplet spread.
*   Strict bed rest for 2 to 3 weeks to minimize cardiac strain.
*   Maintenance of proper hydration and nutrition.

#### 4. Surgical Intervention
*   [[Tracheostomy]] may be urgently required in patients who develop significant laryngeal obstruction to secure the airway.

| Category | Modality | Key Details |
| :--- | :--- | :--- |
| **Toxin Neutralization** | Antidiphtheritic serum | Mainstay of treatment; give early IV/IM after skin test. Dose depends on site/severity. |
| **Antimicrobial** | Aqueous crystalline penicillin G | 100,000–150,000 units/kg/day for 14 days. |
| **Alternative Antimicrobial** | Erythromycin | Used if Penicillin is contraindicated; give for 14 days. |
| **Airway Management** | Tracheostomy | Indicated for severe laryngeal obstruction. |
| **Supportive** | Bed rest & Isolation | 2-3 weeks of bed rest; strict isolation to prevent transmission. |

### Prevention and Contact Management
*   **Immunization:** Routine prevention is achieved through the administration of the diphtheria toxoid as part of the primary immunization schedule.
*   **Contact Tracing:** All close contacts of the patient should be evaluated.
*   **Prophylaxis:** Contacts without full primary immunization, or those who have not received a booster within the preceding 5 years, should immediately receive a diphtheria toxoid booster. 

> **Mnemonic for Diphtheria:**
> **TOXIN**
> **T** - **T**hick gray membrane on tonsils (bleeds on removal)
> **O** - **O**bstruction of airway (may need Tracheostomy)
> **X** - e**X**otoxin mediates systemic damage (Myocarditis, Neuropathy)
> **I** - **I**solate the patient and **I**mmunize contacts
> **N** - **N**eutralize with Antidiphtheritic serum (ADS) immediately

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
