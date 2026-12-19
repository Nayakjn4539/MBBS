---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 309
---

# Cubital Fossa

The cubital fossa is a triangular hollow depression situated on the anterior aspect of the [[elbow joint]]. It is a major transition zone between the arm and the forearm and is homologous to the [[popliteal fossa]] of the lower limb.

> [!warning] Diagram Alert
> boundaries and contents of the cubital fossa showing the triangular shape and enclosed structures

#### Boundaries
The boundaries of the cubital fossa form a distinct triangle on the anterior elbow.

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Lateral Boundary** | Medial border of the [[brachioradialis]] muscle. |
| **Medial Boundary** | Lateral border of the [[pronator teres]] muscle. |
| **Base (Superiorly)** | An imaginary horizontal line joining the medial epicondyle and lateral epicondyle of the [[humerus]]. |
| **Apex (Inferiorly)** | Directed downwards, formed by the crossing of the brachioradialis over the pronator teres muscle. |

#### Roof
The roof covers the cubital fossa from the anterior aspect and is formed by the following layers (from superficial to deep):
1. **Skin**
2. **Superficial Fascia**: Contains important superficial vessels and nerves:
   * The [[median cubital vein]], which securely joins the [[cephalic vein]] and the [[basilic vein]].
   * The lateral cutaneous nerve of the forearm (running alongside the cephalic vein).
   * The medial cutaneous nerve of the forearm (running alongside the basilic vein).
3. **Deep Fascia**
4. **Bicipital aponeurosis**: A flat fascial band expanding from the tendon of the [[biceps brachii]]. It provides crucial protection to the underlying [[brachial artery]] and [[median nerve]], separating them from the superficial median cubital vein.

#### Floor
The floor forms the posterior wall of the fossa and is composed of two muscles:
* **[[Brachialis]]** (forms the upper and medial part of the floor).
* **[[Supinator]]** (forms the lower and lateral part of the floor).

> [!warning] Diagram Alert
> transverse section of the cubital fossa showing the roof, floor, and contents from medial to lateral

#### Contents
The contents of the cubital fossa are arranged in a specific order. 

**Mnemonic to remember the contents from Medial to Lateral: MBBR**
*(Think: **M**y **B**rother **B**rings **R**oses)*
*   **M** – Median nerve
*   **B** – Brachial artery
*   **B** – Tendon of Biceps brachii
*   **R** – [[Radial nerve]]

Detailed anatomical breakdown of the contents:
*   **Median nerve**: Lies most medially. It exits the cubital fossa by passing between the two heads of the pronator teres muscle.
*   **Brachial artery**: Lies lateral to the median nerve. At the level of the neck of the radius, it terminates by bifurcating into its two terminal branches: the radial artery and the ulnar artery.
*   **Tendon of Biceps brachii**: Placed between the brachial artery and the radial nerve.
*   **Radial nerve**: Lies most laterally on a deeper plane. As it descends medial to the lateral epicondyle to enter the fossa, it divides into two terminal branches:
    *   *Deep branch* (also called the [[posterior interosseous nerve]]): Pierces the supinator muscle to supply the extensor compartment.
    *   *Superficial branch*: Continues to run down the anterior compartment of the forearm for some distance.

#### Clinical Anatomy

*   **Venipuncture and Intravenous injections**: The median cubital vein in the roof of the cubital fossa is the vein of choice for intravenous injections, withdrawing blood, and introducing cardiac catheters. It is ideal because it is well-anchored by a perforating vein, meaning it does not slip away during needle piercing, and is separated from the deeper brachial artery by the thick bicipital aponeurosis.
*   **Blood Pressure Measurement**: The brachial artery is universally auscultated in the front of the elbow within the cubital fossa for recording blood pressure.
*   **Supracondylar fracture of the humerus**: A common fracture in young individuals caused by a fall on an outstretched hand. The lower bony fragment is mostly displaced backwards. This fracture can compromise the contents of the cubital fossa, particularly causing:
    *   Direct injury to the median nerve.
    *   Occlusion or laceration of the brachial artery, which can lead to rapid ischemia of the flexor muscles, resulting in a severe contracture deformity known as Volkmann's ischaemic contracture.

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
