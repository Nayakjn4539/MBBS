---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 576
---

# Stress Related Mucosal disease

### Stress-Related Mucosal Disease 

Stress-related mucosal disease encompasses acute mucosal defects, erosions, or ulcerations that develop in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (primarily the stomach and proximal duodenum) secondary to severe physiological or emotional stress. Unlike chronic [[peptic ulcer disease]], these lesions are typically acute, multiple, and superficial.

#### Etiology and Risk Factors
The development of stress ulcers is strongly associated with severe, systemic physiological insults. Major risk factors include:
*   **Severe trauma** and **shock** (e.g., seen in ICU patients)
*   **Extensive burns**
*   **Intracranial conditions** (e.g., brain trauma, intracranial surgery, or [[brain tumours]])
*   **Major surgical procedures**
*   **Emotional stress** (e.g., shock, anger, resentment)
*   **Other irritants:** Heavy alcohol consumption, NSAIDs (decrease prostaglandin E1), and [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].

---

#### Specific Types of Stress Ulcers
There are two classically named eponymous ulcers that fall under the category of stress-related mucosal disease. They are distinguished by their specific underlying etiology.

| Feature | Curling Ulcer | Cushing Ulcer |
| :--- | :--- | :--- |
| **Associated Condition** | Severe, extensive burns | Increased intracranial pressure or CNS trauma |
| **Pathophysiology** | Systemic hypovolemia leads to decreased blood supply, resulting in ischaemic hypoxic injury to the gastric mucosa. | Increased stimulation of the vagus nerve leads to massive hypersecretion of gastric acid. |
| **Gastric Acid Levels**| Normal or decreased | Markedly increased |

> **Mnemonic to remember the difference:**
> *   **CURL**ing ulcer: You get burned by a **CURL**ing iron. (Associated with **burns**)
> *   **CUSH**ing ulcer: You need a **CUSH**ion for your head. (Associated with **head trauma / increased ICP**)

---

#### Pathogenesis
The exact mechanism of ulceration depends on the underlying stressor, but the overarching theme is a breakdown of the normal gastric mucosal barrier. 

1.  **Mucosal Hypoperfusion (Ischaemia):** In most conditions (like shock, sepsis, and burns), gastric acid secretion is actually normal or below normal. The primary driver is systemic hypovolemia and vasoconstriction leading to decreased blood flow. This results in ischaemic hypoxic injury to the mucosal cells.
2.  **Depletion of the Mucus Barrier:** Ischaemia impairs the synthesis of the protective mucus layer and decreases the production of the [[bicarbonate buffer]], rendering the gastric mucosa highly susceptible to acid-peptic digestion.
3.  **Acid Hypersecretion:** Exclusively seen in Cushing ulcers due to direct vagal stimulation.

> [!warning] Diagram Alert
> Flowchart showing the dual pathways of stress ulcer pathogenesis: one branch showing Hypovolemia -> Mucosal Ischaemia -> Decreased Mucus/Bicarbonate -> Acid damage; the other branch showing Brain Injury -> Vagal Stimulation -> Gastric Acid Hypersecretion -> Acid damage

---

#### Morphologic Features

**Gross Pathology:**
*   **Location:** Can occur anywhere in the stomach, followed in decreasing frequency by the first part of the [[Parts of GI System|duodenum]].
*   **Quantity:** Typically **multiple** (more than three ulcers are present in 75% of cases).
*   **Appearance:** Small, circular or oval in shape, usually **less than 1 cm in diameter**. 
*   **Background Mucosa:** Often oedematous with abundant mucus and scattered haemorrhagic spots.
*   **Depth:** They are typically shallow and sharply demarcated.

**Microscopic Pathology:**
*   **Depth of Invasion:** The ulcers are superficial. Unlike chronic peptic ulcers, stress ulcers do not invade the muscular layer (muscularis propria).
*   **Inflammatory Response:** The margins and the base of the ulcer display a variable degree of [[acute inflammation]] and neutrophilic infiltration, depending on the duration of the lesion.
*   **Healing:** Because the lesions are superficial and do not damage the deep structural layers, they heal by complete re-epithelialisation **without leaving any scars**.

---

#### Clinical Features & Complications
Patients are usually already critically ill due to their primary condition. The manifestation of stress-related mucosal disease often presents suddenly as:
*   **Upper Gastrointestinal Bleeding:** Manifesting as painless haematemesis or [[melaena]]. [[Haemorrhage]] is the most common clinical complication.
*   **Perforation:** Though less common because the ulcers are typically shallow, deep ulceration can occasionally lead to perforation of the gastric wall or duodenal wall.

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
