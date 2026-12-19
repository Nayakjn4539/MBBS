---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 664
---

# Ascending Colon

### Gross Anatomy and Location
The ascending colon is approximately 12.5 cm long and forms the first vertical section of the large intestine, extending from the caecum to the right colic (hepatic) flexure. It travels superiorly within the right lateral (lumbar) region until it reaches the inferior surface of the right lobe of the liver, where it bends to the left to become the transverse colon. 

As part of the large intestine, it exhibits three characteristic macroscopic features:
*   **Taeniae coli:** Three thickened, narrow longitudinal bands of smooth muscle.
*   **Haustra (Sacculations):** Pouch-like dilatations of the wall caused by the shorter length of the taeniae coli.
*   **Appendices epiploicae (Omental appendices):** Small, peritoneum-covered, fat-filled pouches on the outer surface.

> [!warning] Diagram Alert
> Gross anatomy and anatomical relations of the ascending colon showing posterior muscular and nerve relations

### Anatomical Relations
The ascending colon is a retroperitoneal structure, being covered by peritoneum only on its anterior and lateral surfaces. 

**Posterior Relations**
It lies directly on the fascia covering the posterior abdominal wall musculature and the lower pole of the right kidney.
*   **Muscles:** Iliacus, quadratus lumborum, and the aponeurosis of the transversus abdominis.
*   **Organs:** Lower pole of the right kidney (separated by pararenal fat).
*   **Nerves:** Subcostal nerve, iliohypogastric nerve, ilioinguinal nerve, and the lateral femoral cutaneous nerve.

> **Mnemonic for Posterior Nerve Relations:**
> **S**illy **I**guanas **I**gnite **L**aughter
> **S**ubcostal, **I**liohypogastric, **I**lioinguinal, **L**ateral femoral cutaneous

**Anterior and Lateral Relations**
*   **Anteriorly:** Coils of the small intestine, the greater omentum, and the anterior abdominal wall.
*   **Laterally:** The right paracolic gutter, which runs longitudinally down the lateral aspect of the ascending colon.

### Vascular and Nerve Supply
The ascending colon is a derivative of the midgut, which dictates its vascular and nervous supply.

| System | Supplying/Draining Structures |
| :--- | :--- |
| **Arterial Supply** | Right colic artery and ileocolic artery (branches of the [[superior mesenteric artery]]). These anastomose to form the marginal artery of Drummond. |
| **Venous Drainage** | Right colic vein and ileocolic vein, which drain into the superior mesenteric vein. This ultimately joins the splenic vein to form the hepatic portal vein. |
| **Lymphatic Drainage** | Epicolic, paracolic, right colic, and ileocolic nodes, draining into the superior mesenteric lymph nodes. |
| **Nerve Supply** | Sympathetic (T10-T11 segments) and parasympathetic (vagus nerve) fibers via the superior mesenteric plexus. |

### Microscopic Anatomy (Histology)
The wall of the ascending colon consists of four standard gastrointestinal layers:

1.  **Mucosa:**
    *   *Epithelium:* Lined by simple columnar epithelium with numerous goblet cells and absorptive cells possessing microvilli (striated border).
    *   *Distinctive Features:* It entirely lacks plicae circulares, villi, and Paneth cells. 
    *   *Glands:* The lamina propria is packed with simple tubular intestinal glands called [[crypts of Lieberkühn]].
    *   *Muscularis mucosae:* Thin inner circular and outer longitudinal smooth muscle layers.
2.  **Submucosa:** Dense irregular connective tissue containing blood vessels, lymphatics, and Meissner's submucosal nerve plexus.
3.  **Muscularis Externa:** Composed of an inner circular layer and a modified outer longitudinal layer of smooth muscle. The outer longitudinal fibers aggregate into three thick bands known as the [[taeniae coli]].
4.  **Serosa/Adventitia:** The posterior surface is covered by adventitia (connective tissue binding it to the posterior abdominal wall), whereas the anterior and lateral surfaces are covered by serosa (visceral peritoneum) featuring the appendices epiploicae.

### Embryology
The ascending colon develops from the postarterial segment of the midgut loop. During embryonic development, the midgut undergoes a complex 270-degree counter-clockwise rotation around the axis of the superior mesenteric artery. Following this rotation, the caecum descends from a subhepatic position to the right iliac fossa, leading to the elongation and definitive placement of the ascending colon in the right lateral region. Its mesentery subsequently fuses with the posterior abdominal wall, rendering it retroperitoneal.

### Surface Marking
The ascending colon can be marked on the anterior abdominal wall by drawing two parallel lines, 5 cm apart, immediately to the right of the right lateral vertical plane. These lines run from the intertubercular plane (representing the upper end of the caecum) superiorly to the level of the 9th costal cartilage (representing the right colic flexure).

### Clinical Anatomy
*   **Paracolic Gutter Fluid Accumulation:** The right paracolic gutter lies lateral to the ascending colon. In an erect or semi-recumbent position, purulence or fluid from the stomach or gallbladder can track down this gutter to the right iliac fossa. Conversely, in a supine patient, infected fluid from a ruptured appendix can ascend along this gutter to collect in the subphrenic space.
*   **Colonoscopy:** The internal mucosa, haustra, and overall health of the ascending colon can be directly visualized and evaluated for polyps or adenocarcinoma through a colonoscopy.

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
