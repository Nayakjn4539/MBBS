---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 263
---

# Peptic Ulcer Disease

### Overview and Etiology
Peptic ulcer disease (PUD) encompasses the formation of ulcers in the gastric mucosa (gastric ulcer) or the duodenal mucosa ([[duodenal ulcer]]). While it is generally considered rare in infancy and childhood, it remains an important cause of chronic or recurrent [[Chronic abdominal pain|abdominal pain]] and gastrointestinal hemorrhage. 

*   **Primary Ulcers**: Strongly associated with **[[Helicobacter pylori]]** infection.
*   **Secondary Ulcers**: Also known as **Curling's ulcers**, these occur secondary to severe stress, such as extensive burns or severe systemic infections, though they have become increasingly rare with modern intensive care.

### Clinical Features
The clinical presentation of peptic ulcer disease in children varies significantly by age. In infancy, the disease may run a silent course until a complication arises. In older children, the clinical picture mirrors that of adult life.

*   **Pain Characteristics**:
    *   **Epigastric pain** or discomfort that is typically *relieved by eating*.
    *   **Night pain** is a very common and characteristic symptom that frequently awakens the child from sleep.
    *   Vague, recurrent abdominal pain that often leads to multiple medical consultations.
*   **Associated Gastrointestinal Symptoms**:
    *   Vomiting occurring 1 to 2 hours after food intake. This can be secondary to **pylorospasm** or actual fibrotic scarring of the pylorus.
    *   Evidence of **[[Immunization during illness#Malnutrition|malnutrition]]** or poor weight gain due to feeding avoidance.
*   **Presentations of Complications**:
    *   **Gastrointestinal hemorrhage**: Can present as severe acute bleeding ([[hematemesis]] or melena) or chronic insidious blood loss leading to [[iron deficiency anemia]].
    *   **Perforation**: Perforation into the peritoneal cavity is extremely rare but presents as an acute surgical abdomen.

> [!warning] Diagram Alert
> flowchart illustrating the clinical presentation and diagnostic algorithm for peptic ulcer disease in pediatric patients

### Diagnosis and Investigations

| Diagnostic Modality | Key Findings and Clinical Utility |
| :--- | :--- |
| **Upper gastrointestinal endoscopy** | The **gold standard** for diagnosis. Allows direct visualization of the ulcer and mucosal changes. The typical appearance of **nodular gastritis** is highly suggestive of *Helicobacter pylori* infection. |
| **Mucosal biopsy** | Taken from the pyloric antrum and [[Parts of GI System\|duodenum]] during [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy\|endoscopy]] to definitively establish the presence of *Helicobacter pylori* via histology or rapid urease testing. |
| **Urea breath test** | The most reliable non-invasive test to detect *Helicobacter pylori* and confirm eradication post-treatment. It relies on the capacity of the bacteria to secrete urease, hydrolyzing orally ingested 13C-labeled urea into ammonia and labeled CO2. *Note: [[Proton pump inhibitors]] must be stopped 2 weeks before the test, and H2-receptor antagonists should not be taken on the day of the test to prevent false negatives.* |
| **Barium meal** | Less invasive but has lower sensitivity; it may not always reveal a peptic ulcer and cannot obtain tissue samples. |

### Management and Eradication Therapy
The primary goal of treating primary peptic ulcer disease is the complete eradication of *Helicobacter pylori*, which promotes rapid mucosal healing and significantly reduces the recurrence of ulcers.

#### Pharmacological Therapy
*   **First-line Triple Therapy**: A standard one-week regimen is generally employed. Two-week regimens offer higher eradication rates but are associated with more adverse effects and poor patient compliance.
*   **Maintenance Antisecretory Therapy**: Continuous treatment with a proton pump inhibitor or H2-receptor antagonist is *not* routinely needed after successful eradication, unless the ulcer was complicated by hemorrhage or perforation. 

| Drug Category | Specific Agents Used | Role in Therapy |
| :--- | :--- | :--- |
| **Proton Pump Inhibitors** | [[Omeprazole]] or [[Lansoprazole]] | Reduces gastric acid secretion to promote healing and optimize antibiotic efficacy. |
| **Antibiotics** | [[Amoxicillin]] | First-line bactericidal agent against *Helicobacter pylori*. Resistance is rare. |
| **Macrolides / [[Nitroimidazoles]]** | [[Clarithromycin]] or [[Metronidazole]] | Used in combination with Amoxicillin. Resistance to these agents can develop during treatment and is a common cause of eradication failure. |

> **Mnemonic for First-Line H. pylori Triple Therapy:**
> **OAC** – "Ulcers **O**ften **A**re **C**ured"
> **O**meprazole
> **A**moxicillin
> **C**larithromycin
> *(If treatment fails due to resistance, substitute Clarithromycin with Metronidazole).*

### Complications
1.  **[[Upper GI bleeding|Gastrointestinal bleeding]]**: Most common complication; can cause life-threatening exsanguination.
2.  **Gastric outlet obstruction**: Secondary to chronic pylorospasm or stricture/scar formation at the pylorus.
3.  **Bowel perforation**: Rare but constitutes a severe abdominal emergency requiring immediate surgical intervention.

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
