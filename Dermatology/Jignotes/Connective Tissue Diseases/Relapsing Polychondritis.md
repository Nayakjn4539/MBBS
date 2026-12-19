---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 157
---

# Relapsing Polychondritis

Relapsing polychondritis is a rare, episodic, and chronic autoimmune disorder characterized by recurrent [[inflammation]] of the articular cartilage and nonarticular cartilage. The relentless inflammatory attacks lead to progressive chondrolysis and the eventual structural collapse of the involved cartilage. 

#### Epidemiology
*   **Gender:** Affects males and females equally.
*   **Age of Onset:** Typically presents in the fourth to fifth decade of life (40–50 years old). 
*   **Clinical Course:** Chronic and highly variable, characterized by unpredictable episodic flares.

#### Clinical Manifestations by Organ System

> [!warning] Diagram Alert
> visual flowchart of organs affected by relapsing polychondritis including the ear, nose, eyes, joints, and respiratory tract

| Organ System | Clinical Presentation | Key Diagnostic Clues |
| :--- | :--- | :--- |
| **Auricular (Ears)** | Swollen, tender, bright-red ears. Associated with [[conductive deafness]] due to soft tissue swelling and cartilaginous obstruction. | *Strictly confines to cartilaginous portions; uniquely SPARES the earlobes!* |
| **Nasal** | Rhinitis with severe crusting and bleeding. Progressive destruction of the nasal septal cartilage. | Results in the classic [[Congenital Syphilis\|saddle nose deformity]]. |
| **Respiratory** | Involvement of the [[larynx]], [[epiglottis]], and bronchi. Leads to hoarseness, coughing, and [[Common Respiratory symptoms#Dyspnea\|dyspnea]]. | Airway collapse is a major cause of morbidity. |
| **Musculoskeletal** | Migratory arthralgia and atypical chest pain. | Frequently misdiagnosed in the ER as costochondritis. |
| **Ocular** | Presents as [[conjunctivitis]], [[scleritis]], or iritis. | Severe disease can lead to irreversible perforation of the globe. |
| **Cardiovascular** | Conduction system abnormalities. | Complete heart block can be the primary presenting sign. |

#### Associated Syndromes: The MAGIC Syndrome
A notable overlap syndrome occurs when patients present with features of both [[Behçet's disease]] and relapsing polychondritis.

*Mnemonic to remember MAGIC syndrome:*
*   **M**outh
*   **A**nd 
*   **G**enital ulcers with
*   **I**nflamed 
*   **C**artilage

*Funny Mnemonic to remember the major features of Relapsing Polychondritis:* 
**"Red Ears Can't Hear, Nose Drops & Heart Stops"**
*   **Red Ears:** Auricular chondritis (spares the lobe)
*   **Can't Hear:** Conductive deafness
*   **Nose Drops:** Saddle nose deformity
*   **Heart Stops:** Complete heart block

#### Diagnostic Workup
*   **Clinical Diagnosis:** Primarily based on identifying typical patterns of recurrent cartilage inflammation.
*   **Imaging:** Endobronchial ultrasonography is highly valuable for evaluating the extent of airway involvement, estimating the size of the affected airway lumen, and guiding the precise placement of airway stents.

#### Treatment and Management Strategies
The therapeutic approach focuses on halting chondrolysis through aggressive immunosuppression. 

**1. Immunosuppressive & Steroid-Sparing Agents**
*   [[Azathioprine]]
*   [[Methotrexate]] 
*   [[Mycophenolate mofetil]] (MMF)
*   [[Cyclophosphamide]]

**2. Biologic Response Modifiers / Targeted Therapies**
Only about half of patients experience a good response, requiring trials of different advanced agents:
*   [[Immunosuppressants|TNF-alpha inhibitors]] (e.g., [[Etanercept]], [[Infliximab]]). *Note: Sustained responses to Etanercept have been documented even in cases where Infliximab has failed.*
*   Anakinra (IL-1 receptor antagonist)
*   Tocilizumab (IL-6 receptor antagonist)
*   [[Rituximab]] (Anti-CD20 monoclonal antibody)
*   [[Immunoglobulins|Intravenous immunoglobulin]] (IVIG)

**3. Surgical & Interventional Management**
*   Placement of airway stents for tracheobronchial collapse.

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
