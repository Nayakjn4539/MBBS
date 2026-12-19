---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 640
---

### Dog Bite Infections 

Infections resulting from dog bites are generally polymicrobial, involving both aerobic and anaerobic flora from the animal's oral cavity as well as potential viral pathogens. The most clinically significant organisms transmitted via dog bites include bacteria such as Pasteurella multocida and Capnocytophaga, and the deadly [[Rabies virus]].

---

#### 1. Bacterial Infections 

##### A. Pasteurella multocida
Pasteurella multocida is the most common organism isolated from human wounds inflicted by the bites of cats and dogs. 
*   **Microbiology**: It is a non-motile, Gram-negative coccobacillus that typically exhibits bipolar staining (appearing like a "safety pin").
*   **Clinical Findings**:
    *   **Local Wound Infection**: The affected area rapidly becomes red, swollen, and extremely painful.
    *   **Systemic Symptoms**: May include variable regional lymphadenopathy and low-grade [[fever]].
    *   **Complications**: Although it primarily exists as a commensal in the animal's respiratory tract, deep inoculation can lead to bacteremia, meningitis (especially following a head injury), appendicitis, and chronic respiratory infections in compromised hosts.
*   **Treatment**: 
    *   **Drug of Choice**: [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] or [[Ampicillin]].
    *   **Alternatives**: Amoxicillin-clavulanate or second-generation cephalosporins. Deep-seated infections require surgical drainage and prolonged antibiotic therapy. 

##### B. Capnocytophaga species
Certain species of this genus (*C. canimorsus* and *C. cynodegmi*) are normal commensals in the mouths of dogs and are directly transmitted by dog bites.
*   **Microbiology**: Highly fastidious, fusiform or filamentous Gram-negative coccobacilli that lack flagella but exhibit gliding motility on agar surfaces. 
*   **Clinical Findings**:
    *   They can occasionally cause periodontal diseases.
    *   In individuals with underlying immunosuppression (e.g., asplenia or hepatic disease), they can cause overwhelming sepsis and bacteremia.
*   **Treatment**: Due to their ability to produce beta-lactamases, the drug of choice is an Ampicillin-sulbactam combination.

> [!warning] Diagram Alert
> Flowchart detailing the clinical progression of a Pasteurella multocida wound infection to systemic bacteremia

---

#### 2. Viral Infections: [[Rabies]]

Rabies virus (a bullet-shaped, enveloped RNA virus from the family *Rhabdoviridae*) is transmitted through the introduction of virus-laden saliva into tissues via an animal bite. In developing countries, domestic dogs are the most important reservoirs for human infection.

##### Pathogenesis and Clinical Manifestations
*   **Viral Spread**: Following local replication at the inoculation site, the virus enters the [[peripheral nervous system]] and travels via retrograde axonal transport to the [[central nervous system]] (CNS). It replicates primarily in the gray matter, followed by centrifugal spread to the [[salivary glands]], [[cornea]], and [[adrenal medulla]]. 
*   **Incubation Period**: Highly variable (typically 1 to 8 weeks, but up to years), depending on the distance from the bite site to the CNS and the viral load.
*   **Neurologic Phase**: Presents as either encephalitic rabies (80% of cases) characterized by hyperexcitability, hallucinations, hydrophobia (painful inability to swallow liquids due to pharyngeal spasms), and aerophobia, or the less common paralytic type.
*   **Outcome**: Progresses to [[coma]] and is almost universally fatal once clinical symptoms begin. 
*   **Histopathology**: Pathognomonic postmortem diagnosis involves identifying Negri bodies (intracytoplasmic eosinophilic inclusions) in the [[hippocampus]] and Purkinje cells of the [[cerebellum]].

##### Management of Dog Bites and Rabies Prevention
Management depends heavily on the severity of the wound and the risk category of the exposure.

**1. General Wound Management**
*   **Physical Cleansing**: Immediate and thorough washing of all bite wounds and scratches with soap and water for at least 15 minutes. 
*   **Chemical Inactivation**: Application of antiseptics such as povidone iodine or alcohol to inactivate residual viruses.
*   **Surgical Care**: Suturing is strictly contraindicated initially as it may spread the virus deeper. Devitalized tissues must be debrided. 
*   **Prophylaxis**: Administer tetanus toxoid and prophylactic antibiotics (e.g., Amoxicillin-clavulanate) to prevent secondary bacterial infections. 

**2. Rabies Post-Exposure Prophylaxis (PEP)**
The World Health Organization classifies exposures to guide the administration of the [[Rabies vaccine]] and Rabies immunoglobulin (RIG).

| Category of Risk | Type of Exposure to Suspected Animal | Recommended Prophylaxis |
| :--- | :--- | :--- |
| **Category I** (No Risk) | Touching or feeding the animal, or licks on intact skin. | No treatment needed if history is reliable. |
| **Category II** (Minor Risk) | Minor scratches or abrasions without bleeding, or nibbling of uncovered skin. | Wound management + Rabies vaccine. Observe the dog for 10 days. |
| **Category III** (Major Risk) | Single or multiple transdermal bites with oozing blood, licks on broken skin or mucous membranes. | Wound management + Rabies immunoglobulin + Rabies vaccine. Observe the dog for 10 days. |

*Note: In cases of Category II and III exposures, the vaccine may be discontinued if the observing dog remains healthy after 10 days.*

> **Mnemonic for Dog Bite Management:**
> **WASH**:
> **W**ound cleansing (Soap & water for 15 mins)
> **A**ntibiotics (Amoxicillin-clavulanate for *Pasteurella*)
> **S**uture avoidance (Leave open initially)
> **H**R IG & Vaccine (Rabies post-exposure prophylaxis if Category II/III)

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
