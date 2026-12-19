---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 598
---

# Shigella Enterocolitis

### Definition and Etiology
Shigella enterocolitis is an acute inflammatory gastroenteritis and the most common cause of bacillary dysentery. It is caused by infection with the Gram-negative bacterial genus [[Shigella]]. The pathogen primarily invades the mucosa of the large intestine, leading to the formation of Shigella-induced ulcers. It frequently acts as an opportunistic infection in patients with [[HIV  AIDS\|HIV infection]], contributing to chronic watery or bloody [[Epidemiology & control of acute diarrheal disease|diarrhea]].

### Clinical Features
*   **Onset:** Typically acute and sudden.
*   **Systemic Symptoms:** Significant [[fever]] and vomiting are prominent clinical hallmarks.
*   **Bowel Symptoms:** Patients present with acute diarrhea progressing to dysentery. 

### Pathologic and Laboratory Findings

#### Macroscopic Examination of Feces
*   **Appearance:** Unformed stool.
*   **Content:** Copious amounts of [[blood]], mucus, and frank pus. 

#### Microscopic Examination of Feces
Microscopy of the fecal sample is highly diagnostic and helps narrow the differential diagnosis of [[intestinal infections]]:
*   **[[Red Cells|Red blood cells]]:** Present as discrete cells (unlike the clumped presentation in amebic dysentery).
*   **Pus cells (Neutrophils):** Numerous, indicating a severe, acute inflammatory reaction.
*   **[[Macrophages]]:** Present in the exudate.
*   **Charcot-Leyden crystals:** Not seen.
*   **Bacteria:** Few, nonmotile bacteria may be observed.

#### Confirmatory Diagnosis
*   **Stool culture:** Positive for *Shigella*.
*   **Antigen Tests:** Negative for *[[Entamoeba histolytica]]*.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Shigella in the colonic mucosa, showing epithelial invasion, acute inflammatory infiltrate (pus cells), and ulcer formation

### Comparative Pathology: Bacillary vs. Amebic Dysentery
Differentiating between the two primary causes of dysentery is a high-yield exam topic.

| Feature | Bacillary Dysentery | Amebic Dysentery |
| :--- | :--- | :--- |
| **Causative Organism** | *Shigella* (most common) | *Entamoeba histolytica* |
| **Onset** | Acute | Gradual |
| **Systemic Symptoms (Fever/Vomiting)** | Significant | Not significant |
| **Macroscopic Stool Appearance** | Unformed with blood, mucus, and pus | Unformed with blood and mucus |
| **Red cells on microscopy** | Discrete | Clumps |
| **Pus cells** | Numerous | Nil or few |
| **Macrophages** | Present | Not seen |
| **Charcot-Leyden crystals** | Not seen | May be present |
| **Specific Microorganisms** | Few, nonmotile bacteria | Many motile trophozoites (some with ingested red cells) |
| **Stool culture** | Positive for *Shigella* | Negative |

### Mnemonic
To remember the key microscopic features of **Shigella** (Bacillary Dysentery):
**SHIGELLA**
**S** - **S**udden onset (Acute)
**H** - **H**igh fever & vomiting
**I** - **I**nflammatory cells (Numerous pus cells)
**G** - **G**ross pus, blood, and mucus in unformed stool
**E** - **E**levated macrophages
**L** - **L**acks Charcot-Leyden crystals
**L** - **L**imited motility (bacteria are nonmotile)
**A** - **A**ntigen for Ameba is Negative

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
