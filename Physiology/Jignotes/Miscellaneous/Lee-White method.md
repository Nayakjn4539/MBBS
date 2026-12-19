---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1542
---

# Lee-White method

### Lee-White Method (Venipuncture Method)

**Overview**
The Lee-White method is a classic clinical and physiological technique used for the determination of clotting time (CT). It measures the time required for a sample of venous blood to coagulate in vitro without the addition of any chemical anticoagulant. 

**Indications**
* Routinely performed prior to any surgical procedure to rule out severe bleeding tendencies.
* Utilized to assess functional defects in the formation of the [[definitive hemostatic plug]].
* Evaluates the overall efficacy of the intrinsic and common pathways of blood coagulation.

**Procedure**
The test must be performed carefully to ensure accurate results, as excessive agitation can alter the clotting time:
1. **Collection:** Perform a clean venipuncture to draw [[blood]] from the patient.
2. **Transfer:** Immediately place the collected blood into a chemically clean glass test tube. *(Note: The bare glass surface acts as an activator for the intrinsic coagulation cascade).*
3. **Monitoring:** Gently tip the tube back and forth approximately every 30 seconds.
4. **Endpoint Determination:** Continue the tipping process until the blood has completely clotted and forms a solid mass. The time from the moment blood enters the syringe to the moment of solid clot formation is recorded as the clotting time.

*Advanced Variations:* Procedures utilizing multiple test tubes have also been devised to determine the clotting time more accurately. Using multiple tubes minimizes the continuous agitation of the blood sample, providing a more precise measurement of the physiological clotting cascade.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step procedure of the Lee-White method from venipuncture to final clot formation in a glass tube

**Normal Values**
* **Normal Range:** **6 to 10 minutes**.
* Prolonged times indicate a potential deficiency in [[clotting factors]], severe [[Drug Induced Thrombocytopenia|thrombocytopenia]], or the presence of an anticoagulant (like [[heparin]]).

**Comparison with Other Methods**
* **Capillary tube method:** The other primary method used for determining clotting time. While the Lee-White method uses venous blood collected via venipuncture, the capillary method uses blood from a minor skin puncture and is routinely used in clinical laboratories for quicker, smaller-scale tests. 

> **Mnemonic for Lee-White Method:**
> **L**et **W**hole **B**lood **G**radually **C**oagulate 
> **L**ee-**W**hite uses **W**hole **B**lood in a **G**lass tube and takes **6-10** minutes to **C**lot.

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
