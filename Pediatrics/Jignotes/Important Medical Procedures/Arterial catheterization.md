---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 571
---

### Arterial Catheterization

**Arterial catheterization** is an advanced medical procedure primarily performed to gain direct access to the arterial circulation. It is crucial for intensive monitoring and frequent blood sampling in critically ill pediatric patients.

#### Indications
*   **Continuous [[blood pressure]] monitoring:** Essential for patients who are hemodynamically unstable.
*   **Frequent [[Etiology and management of respiratory acidosis|arterial blood gas]] monitoring:** Allows for repetitive sampling without the need for multiple painful arterial punctures.

#### Preferred Sites
*   **Radial artery**: The primary site of arterial cannulation in infants and children.
    *   *Special Note:* **Right radial artery cannulation** is specifically indicated when preductal **arterial oxygen tension** must be evaluated and treated in infants with **[[congenital heart disease]]**.
*   **Posterior tibial artery**: Serves as a suitable alternative site.

#### Requirements
*   Non-sterile gloves
*   Distraction therapy (for older, conscious children)
*   **Cannula**
*   Alcohol swabs
*   Appropriate locking bungs and connectors

#### Pre-procedure Assessment: Allen's Test
Before performing a **radial artery cannulation**, an **Allen's test** is mandatory to ensure the patency of the **ulnar artery** and confirm adequate collateral circulation to the hand.
1.  Elevate the hand and ask the child (if old enough) to make a fist for approximately 30 seconds.
2.  Apply firm pressure over both the **radial artery** and **ulnar artery** simultaneously to occlude them.
3.  Ask the child to open the hand; the palm should appear blanched and pallid.
4.  Release the pressure on the **ulnar artery** only.
5.  *Interpretation:* The hand should quickly suffuse with blood and become pink again. If normal color does not return within 10 seconds, the **ulnar artery** is compromised, and it is **unsafe** to proceed with catheterization of the radial artery on that side.

#### Procedure
1.  Support and stabilize the hand and wrist on an arm board. Place the wrist in approximately 30°–45° extension over several gauze pads to bring the artery closer to the skin surface.
2.  Palpate to find the arterial pulse and insert the **cannula** directing it towards the pulse.
3.  *Insertion Angle:* The angle of insertion should be shallower than the angle used for venous cannulation.
4.  Observe for a pulsatile flashback of blood, which confirms arterial entry.
5.  Advance the **cannula** over the needle into the artery and carefully remove the needle.
6.  Securely connect the cannula to lockable bungs or appropriate connectors.
7.  *Troubleshooting:* If the artery is punctured but the catheter refuses to advance, remove the catheter entirely and apply firm pressure to the site for 5 minutes to prevent hematoma formation. 

> [!warning] Diagram Alert
> anatomical landmarks of the wrist demonstrating slight extension and the proper angle for radial artery cannulation

#### Important Precautions
*   **Flushing and Sampling:** When withdrawing blood samples or flushing peripheral **arterial lines**, the action must be performed *slowly*. Executing this with too much haste can cause the artery to go into severe spasm, thereby reducing the lifespan of the line.
*   **Removal:** If there are any signs of **[[Acute Limb ischemia|ischemia]]** in the extremity, the cannula must be removed immediately.

#### Complications
*Mnemonic to remember complications: **BIEI***
*   **B**lood loss: Significant bleeding can occur if there is an accidental disconnection of the catheter from the IV infusion setup.
*   **I**schemia: Prompt withdrawal of the **arterial cannula** is necessary if ischemic changes develop in the limb.
*   **E**mboli: Air or a **blood clot** may embolize to the digits or travel centrally, which can result in severe arteriolar spasm or **ischemic necrosis**.
*   **I**nfection: Introduction of pathogens can lead to localized infection or systemic **[[Sepsis|septicemia]]**.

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
