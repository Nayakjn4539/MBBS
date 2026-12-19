---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 581
---
# Mesentery
The mesentery is a broad, fan-shaped, double-layered fold of [[peritoneum]] that suspends the jejunum and ileum from the posterior abdominal wall. It acts as a major conduit for neurovascular and lymphatic structures traveling between the posterior abdominal wall and the small intestine. 
![Mesentry](https://thumb.wikimedia.org/wikipedia/commons/thumb/5/56/Mesentery_extending_from_the_duodenojejunal_flexure_to_the_ileocecal_junction._(with_label).png/960px-Mesentery_extending_from_the_duodenojejunal_flexure_to_the_ileocecal_junction._(with_label).png)
### Dimensions and Borders
The mesentery consists of two borders: an attached border and a free border.
*   **Attached Border (Root of the Mesentery):** It is approximately 15 cm (6 inches) long and attaches diagonally across the posterior abdominal wall.
*   **Free (Intestinal) Border:** It is highly ruffled and measures approximately 6 meters (20 feet) long, completely enclosing the jejunum and ileum along their entire length.
*   **Breadth:** The distance between the root and the intestinal border is maximum in its central part, measuring about 20 cm (8 inches), and gradually diminishes towards both ends.

### The Root of the Mesentery
The root of the mesentery is directed obliquely downwards and to the right. 
*   **Origin:** It begins at the duodenojejunal flexure, which lies to the left of the L2 vertebra.
*   **Termination:** It ends at the ileocecal junction near the right sacroiliac joint.

> [!warning] Diagram Alert
> diagram showing the structures crossed by the root of the mesentery on the posterior abdominal wall

#### Structures Crossed by the Root of the Mesentery
As the root passes obliquely from the upper left to the lower right, it crosses several major structures on the posterior abdominal wall. From above downwards (left to right), these include:
1.  Third (horizontal) part of the duodenum
2.  Abdominal aorta
3.  Inferior vena cava (IVC)
4.  Right psoas major muscle
5.  Right genitofemoral nerve
6.  Right ureter
7.  Right gonadal (testicular/ovarian) vessels

*Mnemonic to remember the structures crossed by the root:* 
**D**octors **A**lways **I**nspect **P**atients **G**iven **U**nder **G**eneral
(* **D**uodenum, **A**orta, **I**VC, **P**soas major, **G**enitofemoral nerve, **U**reter, **G**onadal vessels*)

### Contents of the Mesentery
The mesentery contains all the vital structures supplying the midgut portion of the small intestine. 
*   **Arterial Supply:** Jejunal and ileal branches of the [[superior mesenteric artery]] forming multiple arterial arcades and vasa recta.
*   **Venous Drainage:** Corresponding tributaries draining into the superior mesenteric vein.
*   **Lymphatics:** Lymphatic vessels (known as lacteals) and approximately 100 to 200 mesenteric lymph nodes.
*   **Nerve Supply:** Sympathetic and parasympathetic autonomic nerve plexuses.
*   **Connective Tissue:** Loose areolar tissue and varying amounts of extraperitoneal fat.

### Distribution of Fat and "Windows"
The distribution of fat within the mesentery varies significantly between its upper (jejunal) and lower (ileal) parts.

| Feature | Upper Part (Jejunal Mesentery) | Lower Part (Ileal Mesentery) |
| :--- | :--- | :--- |
| **Amount of Fat** | Less abundant; tends to accumulate near the root. | More abundant; extends entirely from the root to the intestinal wall. |
| **Mesenteric "Windows"** | Present. Leaves oval or circular fat-free, translucent areas near the intestinal border. | Absent. Fat is thick and obscures the vessels up to the gut wall. |
| **Arterial Arcades** | Only 1 or 2 rows of simple, large arcades. | 3 to 6 rows of complex, smaller arcades. |
| **Vasa Recta** | Long and relatively fewer. | Short and highly numerous. |

### Clinical Anatomy & Embryology
*   **Embryological Origin:** The mesentery is a derivative of the primitive dorsal mesentery of the midgut loop.
*   **Mesenteric Lymphadenitis:** Inflammation of the mesenteric lymph nodes (often due to viral infections in children) can cause severe lower abdominal pain that closely mimics acute appendicitis. 
*   **Volvulus:** Because the small intestine is highly mobile on its mesentery while the root is relatively short, the gut loop can abnormally twist around the axis of the mesentery (volvulus). This condition can compromise the blood supply of the superior mesenteric vessels, leading to ischemia and bowel necrosis.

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
