---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 622
---

### Otitis Externa

Otitis externa is an inflammatory or infectious process affecting the outer ear and the external auditory canal. Based on the clinical presentation and duration, it is broadly classified into acute and chronic forms, each associated with specific microbial etiologies.

> [!warning] Diagram Alert
> anatomy of the outer ear and ear canal highlighting the specific locations of inflammation and purulent discharge in otitis externa

#### Etiology and Classification
The causative agents of otitis externa vary depending on whether the condition is acute or chronic.

**1. Acute Otitis Externa**
Acute infections of the outer ear are caused by a mix of bacterial and fungal pathogens. The most common agents include:
*   **Bacterial:**
    *   *[[Streptococcus pyogenes]]*
    *   *[[Staphylococcus aureus]]*
    *   *[[Pseudomonas aeruginosa]]*
    *   Other *[[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]]*
*   **Fungal (Otomycosis):**
    *   *Aspergillus species* (Particularly *[[Aspergillus niger]]*, which frequently colonizes the respiratory tract and outer ear)
    *   *Candida species*

**2. Chronic Otitis Externa**
When the infection persists and becomes chronic, the microbial flora shifts. The primary agents include:
*   *Anaerobes* (most common cause)
*   *Pseudomonas species*

| Clinical Form | Primary Bacterial Pathogens | Primary Fungal Pathogens |
| :--- | :--- | :--- |
| **Acute Otitis Externa** | *Pseudomonas aeruginosa*, *Staphylococcus aureus*, *Streptococcus pyogenes*, *Gram-negative bacilli* | *Aspergillus niger*, *Candida species* |
| **Chronic Otitis Externa** | *Anaerobes* (most common), *Pseudomonas species* | Typically secondary or mixed |

#### Specific Clinical Syndromes

**Swimmer's Ear**
A common, localized acute form of otitis externa primarily caused by *Pseudomonas aeruginosa*. It is highly associated with exposure to contaminated water environments, such as swimming pools or hot tubs, which facilitates bacterial colonization of the external auditory canal.

**Malignant Otitis Externa**
Also known as **invasive and necrotizing otitis externa**, this is a severe, rapidly progressive, and potentially life-threatening infection. 
*   **Causative Agent:** Exclusively associated with *Pseudomonas aeruginosa*.
*   **At-Risk Populations:** It characteristically occurs in older adult diabetic patients and trauma patients. The infection can aggressively invade adjacent soft tissues, cartilage, and bone.

#### Laboratory Diagnosis
To identify the specific causative agent and guide targeted antimicrobial therapy, proper specimen collection is required:
*   **Specimen Collection:** Swabs should be carefully collected from the outer ear or the site of the purulent discharge. 
*   Depending on the clinical suspicion, specimens are subjected to Gram staining, fungal mounts (e.g., KOH), and appropriate aerobic, anaerobic, or fungal cultures. 

#### Mnemonic for Acute Otitis Externa Pathogens
To remember the diverse microbes causing acute infections, use the mnemonic **"SPACE"**:
*   **S** – *Staphylococcus aureus* / *Streptococcus pyogenes*
*   **P** – *Pseudomonas aeruginosa*
*   **A** – *Aspergillus species*
*   **C** – *Candida species*
*   **E** – *Enteric Gram-negative bacilli*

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
