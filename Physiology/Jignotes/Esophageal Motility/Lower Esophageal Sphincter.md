---
status: pending
tags: []
subject: Physiology
topic: Esophageal Motility
up: 677
---

# Lower Esophageal Sphincter

### Functional Anatomy of the Lower Esophageal Sphincter (LES)
The Lower Esophageal Sphincter is a specialized region of musculature located at the gastroesophageal junction, extending upward for about 3 centimeters above its juncture with the stomach. It functions to regulate the passage of food into the stomach and protect the esophagus from gastric reflux. 

The LES is composed of three distinct components that work together to maintain closure:
1. **Intrinsic sphincter**: Formed by the circular smooth muscle of the lower esophagus, which is anatomically more prominent at the junction with the stomach.
2. **Extrinsic sphincter**: Formed by the crural portion of the diaphragm (a skeletal muscle innervated by the phrenic nerves) that surrounds the esophagus and exerts a pinchcock-like action.
3. **Flap valve**: Created by the oblique or sling fibers of the stomach wall, which help close off the esophagogastric junction and prevent regurgitation when intragastric pressure rises.

> [!warning] Diagram Alert
> Anatomy of the esophagogastric junction illustrating the intrinsic esophageal smooth muscle sphincter, the crural diaphragm forming the extrinsic sphincter, and the gastric sling fibers acting as a flap valve

### Physiology of LES Tone and Relaxation
* **Basal Tone**: Between meals, the LES normally remains **tonically constricted** with an intraluminal resting pressure of about 30 mm Hg. This tonic contraction is essential to prevent the reflux of acidic gastric contents back into the esophagus. A significant fraction of this basal tone is maintained by vagal cholinergic fibers releasing [[acetylcholine]], which causes the intrinsic sphincter to contract.
* **Relaxation during Swallowing**: When a peristaltic wave passes down the esophagus during [[deglutition]], a reflex called "receptive relaxation" occurs in the LES ahead of the food bolus. 
  * This relaxation allows the easy propulsion and entry of swallowed food into the stomach.
  * **Mechanism**: Vagal fibers stimulate interneurons within the myenteric plexus to release inhibitory neurotransmitters—specifically **[[Nitric Oxide]] (NO)** and **Vasoactive Intestinal Polypeptide (VIP)**—which cause the smooth muscle of the sphincter to relax.

### Applied Physiology: Motor Disorders of the Esophagus

#### 1. [[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD) / [[Reflux Esophagitis]]
* **Pathophysiology**: Occurs when the LES becomes incompetent or exhibits intermittent periods of decreased neural drive, failing to maintain adequate tone. This allows acidic gastric contents to reflux into the distal esophagus. Because the esophageal mucosa lacks robust protection against acid, this leads to irritation, esophagitis, and potential scarring or stricture.
* **Clinical Features**: Patients classically experience retrosternal pain and discomfort, commonly described as **heartburn** or indigestion.
* **Complication - [[Barrett's Esophagus]]**: In cases of chronic reflux esophagitis, the normal squamous epithelium of the esophagus can be replaced by columnar epithelium. This phenomenon, known as **columnar metaplasia**, is a dangerous premalignant condition.
* **Treatment**: 
  * **Medical**: Inhibition of gastric acid secretion using **[[H2 receptor antagonists]]** (e.g., ranitidine) or **[[proton pump inhibitors]]** (e.g., omeprazole).
  * **Surgical**: **Fundoplication**, a procedure where a portion of the gastric fundus is wrapped around the lower esophagus to create a short tunnel, mechanically reinforcing the sphincter.

#### 2. [[Achalasia Cardia]]
* **Definition**: "Achalasia" literally translates to "failure to relax." It is a motor disorder characterized by an abnormally high resting tone of the LES, incomplete relaxation during swallowing, and an absence of normal [[esophageal peristalsis]].
* **Pathophysiology**: The underlying defect is a deficiency or degeneration of the **myenteric plexus** (Auerbach's plexus) at the level of the LES. Consequently, there is defective synthesis and release of the relaxing neurotransmitters **Vasoactive Intestinal Polypeptide (VIP)** and **Nitric Oxide (NO)**.
* **Clinical Features**: Food progressively accumulates in the esophagus, leading to inadequate emptying, massive dilatation of the organ (megaesophagus), and severe swallowing difficulties ([[dysphagia]]).
* **Diagnosis**: 
  * A barium meal X-ray classically demonstrates a **"rat tail" appearance**, where the body of the esophagus is massively dilated and the lower sphincter segment is sharply narrowed.
  * Esophagoscopy will reveal retained food and fluid within the esophageal lumen.
* **Treatment**: 
  * Mechanical **pneumatic dilatation** of the sphincter.
  * Surgical incision and weakening of the esophageal muscle layer (**myotomy**).
  * Endoscopic injection of **[[botulinum toxin]]** into the LES, which inhibits acetylcholine release and provides temporary symptomatic relief lasting several months.

> **Mnemonic for Achalasia Features:** **A-C-H-A-L-A-S-I-A**
> *   **A**bsence of peristalsis
> *   **C**hoking/Coughing
> *   **H**igh resting LES tone
> *   **A**ganglionosis (loss of myenteric plexus)
> *   **L**ES fails to relax
> *   **A**ccumulation of food
> *   **S**wallowing difficulty (Dysphagia)
> *   **I**njection of botulinum toxin (Treatment)
> *   **A**ppearance of "Rat Tail" on Barium swallow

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
