---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 629
---

# Inferior Mesenteric Vein

### Formation and Area of Drainage
The **inferior mesenteric vein (IMV)** is a major blood vessel of the abdomen that is notably longer than its corresponding artery. It primarily drains venous blood from the hindgut derivatives, which include the distal transverse colon, descending colon, sigmoid colon, rectum, and the upper part of the anal canal. 

The IMV begins as the continuation of the superior rectal vein (also known as the superior anorectal vein) originating from the upper portion of the internal rectal venous plexus. 

### Anatomical Course and Relations
The upward retroperitoneal journey of the inferior mesenteric vein is characterized by several key anatomical relations:
*   **Origin:** Begins where the superior rectal vein crosses the left common iliac vessels, lying medial to the left ureter.
*   **Ascent:** It courses upwards through the retroperitoneum, lying strictly to the left of the inferior mesenteric artery.
*   **Posterior Relations:** As it ascends, it passes anterior to the left psoas major muscle and the left ureter. It may also cross anterior or ascend medial to the left gonadal vessels. 
*   **Upper Abdomen Relations:** It travels just lateral (and occasionally posterior) to the duodenojejunal flexure. In this specific region, it runs within the free margin of the paraduodenal fold of peritoneum.
*   **Termination Pathway:** Finally, it passes posterior to the lower border of the body of the pancreas and anterior to the left renal vein before reaching its termination. 

> [!warning] Diagram Alert
> flowchart showing the formation, course, tributaries, and termination variations of the inferior mesenteric vein

### Tributaries
The tributaries of the inferior mesenteric vein closely correspond to the branches of the inferior mesenteric artery.

| Tributary Vein | Area Drained |
| :--- | :--- |
| **Superior rectal vein** | Rectum and upper anal canal (begins from the internal rectal venous plexus) |
| **Sigmoid veins** | Sigmoid colon |
| **Left colic vein** | Descending colon and distal transverse colon |

> **Mnemonic for IMV Tributaries:** 
> "**S**uper **S**mart **L**earners" 
> **S**uperior rectal vein, **S**igmoid veins, **L**eft colic vein.

### Termination Variations
While the arterial counterpart originates directly from the aorta, the venous drainage is highly variable at its termination into the portal system.

| Termination Pattern | Frequency |
| :--- | :--- |
| Into the **[[splenic vein]]** | Most common anatomical presentation. |
| Into the **Superior Mesenteric Vein (SMV)** | Recognized anatomical variant. |
| Into the **Confluence** | Drains directly into the junction where the splenic and superior mesenteric veins meet. |

### Clinical Anatomy
*   **Portosystemic Anastomosis & Hemorrhoids:** The IMV participates in a critical portosystemic anastomosis at the lower end of the rectum/anal canal. The superior rectal vein (portal system) anastomoses with the middle and inferior rectal veins (systemic system). In cases of [[portal hypertension]] (such as in liver cirrhosis), this anastomotic connection becomes engorged, leading to the formation of internal hemorrhoids (piles) that can rupture and bleed painlessly during defecation. 
*   **Paraduodenal Hernia Surgery:** During surgical reduction of a strangulated internal hernia within the duodenojejunal recess, the paraduodenal fold may need to be incised to enlarge the space. Surgeons must remember that the inferior mesenteric vein runs within the free margin of this fold and must be carefully ligated if the fold is cut.
*   **Streamline Flow of Portal Blood:** The flow of blood in the portal vein is streamlined. Blood drained via the inferior mesenteric vein (which is relatively lacking in nutrients like amino acids compared to the midgut drainage) preferentially flows to the left lobe of the liver. This makes the left lobe more susceptible to fibrosis and nutritional injury.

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
