---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 339
---

# Superficial Veins of Upper Limb

### General Features of Superficial Veins
The superficial veins of the upper limb are primarily located within the [[superficial fascia]]. They possess distinct characteristics that adapt them for efficient venous return against gravity and daily functional demands:
*   **Avoidance of Pressure Points**: These veins are conspicuously absent in the palm (fist area), along the ulnar border (supporting border) of the forearm, and on the back of the arm in the trapezius region. This distribution results in a spiral course from the dorsal to the ventral surface of the limb.
*   **Valves**: They contain numerous venous valves, which are more abundant in the distal segments compared to the proximal parts, ensuring unidirectional blood flow.
*   **Wall Structure**: The walls of these veins are relatively thick due to the presence of [[smooth muscle]], fibrous tissue, and elastic tissue.
*   **Preaxial vs. Postaxial**: The preaxial vein ([[cephalic vein]]) is significantly longer than the postaxial vein ([[basilic vein]]), draining much higher up at the root of the limb. 

> [!warning] Diagram Alert
> Outline of the superficial veins of the upper limb including the dorsal venous arch, cephalic vein, basilic vein, and median cubital vein

### Dorsal Venous Arch
Most of the venous blood from the palm drains into the [[dorsal venous arch]] via marginal and perforating veins, ensuring that gripping objects does not impede venous return. 
*   **Location**: It lies superficially on the dorsum of the hand.
*   **Afferent Tributaries**: It receives three dorsal metacarpal veins, a dorsal digital vein from the medial side of the little finger, a dorsal digital vein from the radial side of the index finger, and two dorsal digital veins from the thumb.
*   **Efferent Drainage**: The arch gives rise to the cephalic vein laterally and the basilic vein medially.

### Major Superficial Veins of the Upper Limb

#### Cephalic Vein (Preaxial Vein)
*   **Origin**: Begins at the lateral end of the dorsal venous arch.
*   **Course**: 
    1. Crosses the roof of the anatomical snuffbox.
    2. Winds around the lateral border of the distal forearm.
    3. Ascends along the anterolateral surface of the forearm and the lateral arm, sitting in the groove lateral to the biceps brachii muscle.
    4. Travels superiorly into the deltopectoral groove and reaches the deltopectoral triangle.
*   **Termination**: Pierces the [[clavipectoral fascia]] to empty into the [[axillary vein]].
*   *Note*: An accessory cephalic vein is occasionally present, which joins the main cephalic vein near the elbow. It may also have a small communicating branch crossing the [[clavicle]] to join the external jugular vein.

#### Basilic Vein (Postaxial Vein)
*   **Origin**: Begins at the medial end of the dorsal venous arch.
*   **Course**:
    1. Ascends along the posterior aspect of the medial border of the forearm.
    2. Winds around the medial border near the elbow to reach the anterior surface of the medial epicondyle.
    3. Ascends along the medial margin of the [[biceps brachii]] into the middle of the arm.
*   **Termination**: Pierces the [[deep fascia]] in the mid-arm to join the venae comitantes of the [[brachial artery]], subsequently forming the axillary vein.

#### Median Cubital Vein
*   **Location**: Situated in the superficial fascia overlying the [[cubital fossa]] at the anterior elbow.
*   **Course**: Runs obliquely upwards and medially, connecting the cephalic vein to the basilic vein.
*   **Relations**: It is separated from the underlying brachial artery and [[median nerve]] by a thick fascial band known as the bicipital aponeurosis.

#### Median Vein of the Forearm
*   **Origin**: Begins from the palmar venous network.
*   **Termination**: Typically ascends the anterior forearm to drain into the [[median cubital vein]], though variations exist where it may drain into the basilic vein or cephalic vein.

### Summary Table: Cephalic vs. Basilic Vein
| Feature | Cephalic Vein | Basilic Vein |
| :--- | :--- | :--- |
| **Embryological Origin** | Preaxial vein | Postaxial vein |
| **Origin Site** | Lateral end of dorsal venous arch | Medial end of dorsal venous arch |
| **Course in Arm** | Ascends in the deltopectoral groove | Ascends medial to the biceps brachii |
| **Termination** | Pierces clavipectoral fascia to join axillary vein | Pierces deep fascia to join brachial veins forming axillary vein |

> *Mnemonic to remember vein positions*: **C**ephalic goes to the **C**eiling (lateral/superior), **B**asilic goes to the **B**ody (medial/inferior).

### Clinical Anatomy
*   **Venipuncture and Intravenous Injections**: The median cubital vein is the universally preferred site for drawing blood, administering intravenous fluids, and inserting cardiac catheters. It is chosen because it is tethered by a deep perforating vein, preventing it from rolling or slipping away during needle insertion.
*   **Protection of Deep Structures**: During venipuncture at the cubital fossa, the bicipital aponeurosis serves as a vital shield, protecting the deeper brachial artery and median nerve from accidental needle puncture.
*   **Alternate Venous Drainage Route**: In cases of [[breast carcinoma]] requiring mastectomy and extensive axillary lymph node dissection, a segment of the axillary vein may occasionally be excised. If this occurs, the minor communicating channel between the cephalic vein and external jugular vein enlarges significantly to provide crucial collateral venous drainage for the upper limb. 
*   **Access Sites**: In patients with collapsed veins, the cephalic vein at the anatomical snuffbox or the dorsal venous network of the hand serve as excellent alternative sites for placing an indwelling cannula.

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
