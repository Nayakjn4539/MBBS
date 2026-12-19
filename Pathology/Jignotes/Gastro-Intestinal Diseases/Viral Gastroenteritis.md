---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 605
---

# Viral Gastroenteritis

### Etiology of Viral Gastroenteritis

Viral gastroenteritis is a major cause of acute diarrhea globally. The most common viral agents responsible for this condition include:
*   **[[Acute Diarrhoeal Diseases|Rotavirus]]**: A leading cause of watery diarrhea and enteritis, especially in infants and young children.
*   **Norwalk-like viruses (Norovirus)**: Frequently associated with epidemic outbreaks of viral gastroenteritis.
*   **[[Poliovirus]]**: Infection typically begins with viral replication in the mucosa of the [[pharynx]] and gut, leading to a subclinical or mild gastroenteritis before potential dissemination to the [[central nervous system]].
*   **[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV)**: Can cause severe colitis, intestinal necrosis, and ulceration resulting in debilitating [[Epidemiology & control of acute diarrheal disease|diarrhea]], predominantly in immunocompromised individuals such as those with [[HIV  AIDS\|HIV infection]].
*   **Other viruses**: [[Adenovirus]] and Astrovirus are also implicated in gastrointestinal infections.

*Mnemonic for common viral causes:* **CRANP** (Cytomegalovirus, Rotavirus, Adenovirus, Norovirus, Poliovirus).

### Pathogenesis

*   **Transmission**: The primary mode of spread for enteric viruses like Poliovirus is the fecal-oral route. 
*   **Mechanism of Injury**: The viruses infect the intestinal epithelium and multiply within the mucosa. The infection typically results in a noninflammatory gastroenteritis. Because the mechanism is largely non-inflammatory, there is an absence of significant mucosal destruction or deep tissue invasion compared to invasive bacterial pathogens.
*   **Resultant Diarrhea**: The viral replication disrupts normal fluid absorption, leading to the passage of large volumes of unformed, liquid stools.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of viral gastroenteritis from fecal-oral transmission to viral replication in the intestinal mucosa and resulting watery diarrhea

### Clinical Features

*   **Watery diarrhea**: Copious, unformed, watery stool is the hallmark of the disease.
*   **Systemic symptoms**: Patients often present with nausea, vomiting, low-grade [[fever]], and abdominal cramps.
*   **[[Metabolic Acidosis|Dehydration]]**: Due to excessive fluid loss from watery diarrhea, patients (especially children) rapidly develop dehydration, which is the primary cause of morbidity.

### Laboratory Diagnosis

Diagnostic tests are mostly aimed at ruling out other infectious causes of acute diarrhea (such as bacteria or parasites) and establishing the non-inflammatory nature of the infection.

#### Stool Examination
*   **Macroscopic Examination**: The fecal sample appears unformed, loose, and watery. It typically lacks mucus, [[blood]], or pus, which differentiates it from bacillary dysentery or [[amebiasis]].
*   **Microscopic Examination**: Examination of feces for [[Functions of Blood\|white blood cells]] (WBCs) or pus cells is a critical preliminary step; in viral gastroenteritis, WBCs are absent or nil, pointing towards a non-inflammatory etiology. [[Red Cells|Red blood cells]] are also not seen.

#### Advanced Detection Methods
*   **Viral Antigen Detection**: Antigens can be detected directly in random stool samples using commercial diagnostic kits.
*   **Molecular Methods**: [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) can be utilized on stool samples to detect specific viral nucleic acids.

### Differential Diagnosis of Acute Diarrhea

It is crucial to differentiate viral gastroenteritis from other forms of infectious enterocolitis using stool examination characteristics.

| Feature | Viral Gastroenteritis | Bacillary Dysentery | Amebic Dysentery |
| :--- | :--- | :--- | :--- |
| **Common Agent** | Rotavirus, Norwalk-like viruses | [[Shigella]] species | [[Entamoeba histolytica]] |
| **Stool Appearance** | Watery, unformed | Unformed with blood, mucus, and pus | Unformed with blood and mucus |
| **Stool RBCs** | Absent | Present (many) | Present (clumps) |
| **Stool WBCs/Pus Cells** | Absent / Nil | Present (clumps) | Nil or few |
| **Specific Microscopic Findings** | None | Bacteria | Trophozoites of E. histolytica with ingested RBCs |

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
