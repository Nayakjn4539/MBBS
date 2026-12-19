---
status: Done
tags: []
subject: Anatomy
topic: Embryology
up: 240
---
# Development of Mesentery
The [[mesentery]] is a double-layered fold of visceral peritoneum that acts as a suspensory ligament, connecting the developing primitive gut tube to the body wall. It provides a secure pathway for neurovascular structures and lymphatics to reach the developing gastrointestinal tract.

## Origin and Formation
*   The mesenteries originate from the splanchnopleuric mesoderm^[![splanchnopleuric mesoderm](https://i.pinimg.com/736x/4b/b5/f9/4bb5f918b50591b43ba48aa9d3880736.jpg)] (the visceral layer of the [[intraembryonic coelom]]) surrounding the endoderm-lined gut tube. 
*   As the gut grows and moves ventrally into the abdominal cavity, the medial walls of the intraembryonic coelom converge behind it. 
*   This convergence traps a layer of intervening mesenchyme, forming the definitive double-layered mesenteries.

> [!warning] Diagram Alert
> Cross-section of a developing embryo showing the endodermal gut tube suspended by the dorsal and ventral mesenteries dividing the intraembryonic coelom
![dorsal and ventral mesenteries](https://i.pinimg.com/1200x/f7/ef/31/f7ef3123ddfa14da674f110a7e6ccf02.jpg)
#### The Primitive Mesenteries: Dorsal and Ventral
Initially, the peritoneal cavity is divided into right and left halves by the primitive mesenteries. 

| Feature         | Dorsal Mesentery                                                                                                      | Ventral Mesentery                                                                                                                       |
| :-------------- | :-------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| **Extent**      | Extends continuously from the caudal end of the foregut (esophagus/stomach) all the way down to the hindgut (rectum). | Exists *only* in the region of the terminal foregut (stomach and upper duodenum); connects to the anterior body wall and [[diaphragm]]. |
| **Derivatives** | Dorsal mesogastrium, mesoduodenum, mesentery of small intestine, [[transverse mesocolon]], and [[sigmoid mesocolon]]. | Divided by the rapid growth of the developing liver into the [[lesser omentum]] and the [[falciform ligament]].                         |
| **Fate**        | Persists, modifies, or fuses with the posterior abdominal wall during gut fixation.                                   | Mostly disappears caudal to the duodenum, allowing the peritoneal cavity to become continuous across the midline.                       |

#### Mesenteric Changes by Gut Region

**1. Foregut Mesenteries**
*   **Stomach & Dorsal Mesogastrium:** During development, the stomach undergoes a 90° clockwise rotation along its longitudinal axis. This pulls the dorsal mesogastrium to the left, causing it to fold and bulge downwards, forming the large [[greater omentum]] and the inferior recess of the [[lesser sac]] (omental bursa). 
*   The [[spleen]] develops within the mesenchyme of the dorsal mesogastrium, effectively dividing it into the gastrosplenic ligament and the lienorenal ligament.
*   **Duodenum:** As the stomach rotates, the duodenum is displaced to the right against the posterior abdominal wall. The mesoduodenum fuses with the parietal peritoneum, causing most of the duodenum to become a retroperitoneal organ.

**2. Midgut Mesenteries & Rotation**
*   The midgut loop is suspended exclusively by the dorsal mesentery. The [[superior mesenteric artery]] runs exactly in its central axis.
*   Due to rapid elongation of the gut and liver, the midgut herniates into the umbilical cord, creating a [[physiological umbilical hernia]].
*   During this herniation and its subsequent return to the abdominal cavity, the midgut loop undergoes a massive 270-degree counterclockwise rotation around the axis of the superior mesenteric artery.

#### Fixation of the Gut (Process of Zygosis)
After the intestines return to the abdominal cavity, the mesenteries are pressed against the posterior abdominal wall, leading to selective adhesion and absorption (fixation).
*   **Retroperitonealization (Loss of Mesentery):** The mesenteries of the [[ascending colon]] and [[descending colon]] are pressed against the posterior parietal peritoneum. The apposed mesothelial layers fuse and degenerate, leaving a fibrous fusion plane known as Toldt's fascia. As a result, these segments become retroperitoneal.
*   **Persistence of Mesentery:** 
    *   The [[jejunum]] and [[ileum]] retain their mobility via the definitive mesentery of small intestine.
    *   The [[transverse colon]] retains the transverse mesocolon.
    *   The [[sigmoid colon]] retains the sigmoid mesocolon.

#### Anatomy of the Definitive Mesentery of the Small Intestine
Due to the rotation and fixation of the gut, the root of the definitive mesentery attaches obliquely across the posterior abdominal wall. It extends from the duodenojejunal flexure to the right [[sacroiliac joint]].

*Mnemonic for the structures crossed by the root of the mesentery (from superior-left to inferior-right):*
**"3 D**ucks **A**nd **I**guanas **P**lay **R**ight **U**nder **G**onads"
*   **3 D**: **3**rd part of **D**uodenum
*   **A**: **A**bdominal Aorta
*   **I**: **I**nferior Vena Cava (IVC)
*   **P**: Right **P**soas major muscle
*   **R** & **U**: **R**ight **U**reter
*   **G**: Right **G**onadal vessels.

#### Modern Anatomical Concept
*   **The Mesenteric Model:** Recent surgical and anatomical appraisals classify the entire mesentery as a single, continuous organ extending unbroken from the duodenojejunal flexure down to the anorectal junction. 

## Clinical Anatomy and Developmental Anomalies
*   **Non-rotation of midgut:** The 180-degree rotation during the return of the midgut loop fails to occur. The small intestine lies entirely in the right half of the abdomen, and the large intestine lies entirely in the left.
*   **Reverse rotation:** The midgut rotates clockwise instead of counterclockwise. The duodenum ends up positioned anterior to the superior mesenteric artery, and the transverse colon becomes trapped posteriorly.
*   **Mobile cecum & Volvulus:** Occurs when the mesentery of the ascending colon fails to fuse with the posterior abdominal wall (failure of fixation). The freely mobile gut can easily twist upon itself, leading to strangulation and ischemia.
*   **Omphalocele:** Failure of the midgut loop and its supporting mesentery to return to the abdominal cavity from the umbilical cord, resulting in abdominal viscera protruding through the umbilicus, covered only by the amniotic membrane.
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
