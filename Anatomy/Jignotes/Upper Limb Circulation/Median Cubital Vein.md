---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 342
---

# Median Cubital Vein

The median cubital vein is a prominent superficial vein located in the upper limb, specifically within the region of the anterior elbow. It serves as a major venous communication channel, connecting the superficial venous networks of the lateral and medial forearm. 

#### Anatomical Course and Origin
*   **Origin:** The vein typically arises from the [[cephalic vein]] approximately 2.5 cm distal to the lateral epicondyle of the [[humerus]].
*   **Trajectory:** It courses obliquely upwards and medially across the roof of the [[cubital fossa]].
*   **Termination:** It terminates by draining into the [[basilic vein]] approximately 2.5 cm proximal to the transverse skin crease of the elbow.

#### Important Anatomical Relations
Understanding the superficial and deep relations of the median cubital vein is crucial for avoiding iatrogenic injuries during medical procedures:
*   **Superficial Relations:** The vein lies within the superficial fascia of the roof of the cubital fossa, accompanied by superficial nerve branches. 
*   **Deep Relations:** The vein passes directly superficial to the bicipital aponeurosis. This deep fascial band acts as a vital protective barrier, separating the superficial median cubital vein from the deeply situated [[brachial artery]] and the [[median nerve]].

#### Tributaries and Anatomical Variations
*   **Main Tributary:** It frequently receives the median vein of the forearm, a vessel that originates from the palmar venous network and ascends the anterior forearm.
*   **Anatomical Variations:** When the median cubital vein is exceptionally large, it transfers the vast majority of venous blood from the lateral side to the basilic vein. In such variations, the proximal segment of the cephalic vein in the upper arm may become significantly diminished or entirely absent. 
*   **Alternative Venous Patterns:** Sometimes the median vein of the forearm divides into two branches just distal to the elbow; one branch joins the basilic vein (forming a median basilic vein) and the other joins the cephalic vein (forming a median cephalic vein), replacing a single median cubital vein.

#### Clinical Anatomy and Applied Importance

**1. The Vein of Choice for Venepuncture**
The median cubital vein is universally preferred by healthcare professionals for intravenous injections, blood withdrawal from donors, and the introduction of cardiac catheters. 
*   *Why is it preferred?* 
    *   **Anchorage:** It is securely fixed to deep structures by a perforating vein, preventing it from rolling or slipping away during needle piercing.
    *   **Safety:** The thick, underlying bicipital aponeurosis protects the brachial artery and median nerve from accidental puncture.
    *   **Efficiency:** It provides a direct and wide-caliber route that reliably shunts a large volume of blood.

**2. Technique for Venous Engorgement**
To make the superficial cubital veins more prominent for cannulation, tight pressure (such as a tourniquet) is applied around the mid-arm. The patient is then asked to repeatedly clench and release their fist, which contracts the forearm muscles, increasing venous return that gets trapped in the superficial veins by the tourniquet. 

**3. Surgical and Procedural Cautions**
While the bicipital aponeurosis generally protects deeper structures, an anomalous superficial ulnar artery may occasionally branch high and run subcutaneously, passing superficial to the aponeurosis. In such rare cases, the artery's pulsations must be carefully palpated to avoid accidental arterial puncture during venepuncture attempts. 

| Anatomical Feature | Description |
| :--- | :--- |
| **Origin** | cephalic vein (~2.5 cm distal to the lateral epicondyle). |
| **Termination** | basilic vein (~2.5 cm above the elbow crease). |
| **Deep Structures** | bicipital aponeurosis, brachial artery, median nerve. |
| **Major Tributary** | median vein of the forearm. |
| **Clinical Role** | Primary site for intravenous injections and blood withdrawal. |

> [!warning] Diagram Alert
> Illustration of the anterior aspect of the right cubital fossa showing the cephalic vein, basilic vein, median cubital vein, and the underlying bicipital aponeurosis protecting the brachial artery

#### Mnemonic
To easily remember the direction of blood flow and the connection of the median cubital vein:
**C**uban **M**edical **B**oard 
*(**C**ephalic vein connects via the **M**edian cubital vein to the **B**asilic vein)*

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
