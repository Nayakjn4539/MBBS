---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 381
---

# Biceps Brachii

The biceps brachii is a prominent, two-headed muscle located in the anterior compartment of the arm. It is a composite muscle that crosses both the [[shoulder joint]] and the [[elbow joint]], acting primarily on the forearm. 

> [!warning] Diagram Alert
> anatomical illustration showing the two heads of origin of the biceps brachii muscle continuing into its fusiform belly and inserting into the radial tuberosity and bicipital aponeurosis

#### Anatomical Attachments

| Muscle Head / Part | Attachment Site |
| :--- | :--- |
| **Short head (Origin)** | Arises from the apex of coracoid process of the [[scapula]]. |
| **Long head (Origin)** | Arises from the supraglenoid tubercle of the scapula. The tendon of the long head runs an intracapsular course through the shoulder joint. |
| **Distal Insertion** | The main tendon inserts into the rough posterior part of the radial tuberosity. The anterior part of this tuberosity is covered by a [[bursa]]. |
| **Bicipital aponeurosis** | A medial fibrous expansion of the tendon that extends to the [[ulna]] and deep fascia of the forearm. It importantly separates the superficial [[median cubital vein]] from the deeper [[brachial artery]]. |

#### Innervation and Blood Supply
*   **Nerve Supply:** The muscle is innervated by the [[musculocutaneous nerve]], which derives from the ventral rami of the spinal cord segments C5 and C6. This nerve is a branch of the lateral cord of the brachial plexus and typically pierces the adjacent coracobrachialis muscle before lying between the biceps brachii and the underlying [[brachialis]].
*   **Blood Supply:** It receives its primary vascular supply from muscular branches of the brachial artery.

#### Actions and Functions
The biceps brachii functions as a powerful actuator for the upper limb:
1.  **Supination:** It is a strong [[supinator]] of the forearm, especially effective when the elbow is flexed. 
2.  **Flexion of the Forearm:** It acts as a powerful flexor of the forearm at the elbow joint. 
3.  **Flexion of the Arm:** It serves as an accessory flexor of the arm at the glenohumeral joint.

#### Clinical Anatomy

*   **[[Cubital Fossa]] Relations:** The tendon of the biceps brachii is a central landmark in the cubital fossa. The structures passing through this fossa from medial to lateral are the [[median nerve]], brachial artery, **tendon of the biceps brachii**, and the [[radial nerve]] (located on a deeper plane).
*   **Testing the Muscle:** The muscle can be clinically tested by having the patient flex their elbow against resistance provided by the examiner. The hardening of the biceps brachii muscle belly can be easily seen and palpated.
*   **Biceps Reflex:** Tapping the distal tendon of the biceps brachii with a reflex hammer (while the forearm is pronated and partially extended) tests the integrity of the musculocutaneous nerve and predominantly the spinal cord segment C6. A normal response is a jerk-like flexion of the elbow joint.
*   **Venipuncture Protection:** The bicipital aponeurosis is clinically significant during venipuncture of the median cubital vein, as it provides a protective fascial barrier over the brachial artery and median nerve.

#### Mnemonics

**Origins of the Biceps Brachii:**
To remember which head attaches to which bony landmark, use the following memory aid:
> *"You walk **shorter** to a street **corner**. You ride **longer** on a **super**highway."*
*   **Short** head originates from the **cor**acoid process.
*   **Long** head originates from the **supra**glenoid tubercle.

**Contents of the Cubital Fossa (Medial to Lateral):**
> ***MBBR***
*   **M** - Median nerve
*   **B** - Brachial artery
*   **B** - Biceps brachii tendon
*   **R** - Radial nerve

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
