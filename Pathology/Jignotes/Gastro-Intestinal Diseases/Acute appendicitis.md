---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 622
---

# Acute appendicitis

### Definition
Acute appendicitis is the acute inflammation of the appendix and constitutes one of the most common surgical emergencies presenting as an acute abdomen. 

### Etiology
The causes of acute appendicitis are broadly categorized into obstructive and non-obstructive factors.

**1. Obstructive Causes** (Most common)
*   **Faecolith / Appendicolith:** The most common cause in adults.
*   **Diffuse lymphoid hyperplasia:** The most common cause in children.
*   **Foreign body:** Ingested seeds, pins, etc.
*   **Parasites / Worms:** such as *[[Enterobius vermicularis]]* (pinworm) or *Oxyuris vermicularis*.
*   **Tumour / Neoplasm:** e.g., Carcinoid tumour causing luminal blockage.
*   **Calculi** 

**2. Non-Obstructive Causes**
*   Haematogenous spread of a generalized bacterial infection.
*   Vascular occlusion.
*   Inappropriate diet lacking dietary roughage.

*Mnemonic for Obstructive Causes:* **FLINT**
*   **F**oreign body
*   **L**ymphoid hyperplasia
*   **I**nfection (parasitic worms)
*   **N**eoplasm
*   **T**urd (Faecolith)

### Pathogenesis
> [!warning] Diagram Alert
> flowchart illustrating the sequence of events in the pathogenesis of acute appendicitis starting from luminal obstruction to ischemic injury and gangrene

The progression from a healthy appendix to a gangrenous one follows a sequential cascade of events:
1. **Luminal Obstruction:** Blockage by a faecolith, lymphoid hyperplasia, or other causes.
2. **Fluid Accumulation:** Continuous mucinous fluid secretion by the appendiceal mucosa accumulates in the closed distal lumen.
3. **Pressure Rise:** This causes an increase in the intraluminal pressure and distension of the organ.
4. **Vascular Compromise:** The high pressure collapses the thin-walled draining veins, which impairs [[Ovaries#Venous Drainage|venous drainage]] and leads to interstitial oedema.
5. **Ischaemia & Bacterial Overgrowth:** Arterial blood flow eventually drops, causing ischaemic injury to the appendiceal wall. This compromised environment allows rapid bacterial proliferation.
6. **Acute Inflammation:** Exudation of [[Leukocyte Classification#Neutrophils|neutrophils]] into the wall leads to clinically overt acute appendicitis.

### Morphological Features

**Gross Pathology:**
The macroscopic appearance depends entirely on the evolutionary stage of the disease at the time of surgical removal:
*   **Early Acute Appendicitis:** The appendix is swollen and enlarged. The serosa shows hyperaemia and appears dull and granular.
*   **Acute Suppurative Appendicitis:** The serosa becomes heavily coated with a fibrinopurulent exudate and prominent engorged vessels. The mucosa shows marked ulceration and [[Tissue Necrosis|necrosis]].
*   **Acute Gangrenous Appendicitis:** Mucosal ulceration extends transmurally. The appendix becomes extremely soft, friable, and its surface is coated with greenish-black gangrenous necrosis. An impacted faecolith is often visible within the lumen.

**Microscopic Pathology:**
The definitive histological hallmark required for the diagnosis of acute appendicitis is the presence of **neutrophilic infiltration** extending into the **muscularis propria**.

| Feature | Normal Appendix | Acute Appendicitis (Progressive Stages) |
| :--- | :--- | :--- |
| **Serosa** | Thin, glistening | Congested subserosal vessels, coated with fibrinopurulent exudate |
| **Mucosa & Submucosa** | Intact glands, abundant lymphoid tissue | Oedema, sloughing, ulceration, and dense neutrophilic infiltration |
| **Muscularis Propria** | No inflammatory cells | **Diagnostic neutrophilic infiltration** with potential microabscesses |
| **Vessels** | Normal | Frequently thrombosed in advanced/gangrenous stages |

### Clinical Features
The typical patient is a child or young adult. The classic presentation follows a highly predictable sequence. 

*Mnemonic for Clinical Features:* **PAIN**
*   **P** - **Pain:** Colicky periumbilical pain that characteristically shifts and localizes to the right iliac fossa (specifically at the McBurney point).
*   **A** - **Anorexia:** Accompanied heavily by nausea and vomiting.
*   **I** - **Increased Heart Rate:** Tachycardia and a mild grade pyrexia (fever).
*   **N** - **Neutrophilia:** Marked neutrophilic leucocytosis seen on complete blood counts.

### Complications
If the inflamed appendix is not promptly removed (via appendicectomy), the condition can rapidly progress to severe, life-threatening complications:
*   **Rupture / Perforation:** Leads to the spillage of purulent and faecal contents into the abdominal cavity.
*   **[[Peritonitis]]:** Severe inflammation of the peritoneal cavity, manifesting clinically with extreme abdominal guarding and rebound tenderness.
*   **Periappendiceal abscess:** A localized collection of pus effectively walled off by the omentum around the ruptured appendix.
*   **Portal pyaemia (Pylephlebitis):** Spread of septic emboli through the portal venous system, which can seed the liver and cause single or multiple pyogenic liver abscesses.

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
