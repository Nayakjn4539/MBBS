---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 335
---

# Brachial Artery

### Origin and Extent
The brachial artery is the chief arterial supply of the upper limb. It is the direct continuation of the [[axillary artery]]. 
*   **Beginning:** It begins at the lower border of the teres major muscle.
*   **Termination:** It ends in the front of the elbow at the level of the neck of the [[radius]], just medial to the tendon of the biceps brachii muscle. At this point, it bifurcates into its two terminal branches: the radial artery and the ulnar artery.

### Course
*   The artery begins on the medial side of the upper arm.
*   As it runs downwards, it gradually spirals and inclines slightly laterally to reach the anterior aspect of the arm and enter the [[cubital fossa]].
*   Throughout its course, it is closely accompanied by the [[median nerve]], which forms a prominent neurovascular bundle with the artery.

> [!warning] Diagram Alert
> anatomical drawing showing the anterior view of the arm, depicting the course of the brachial artery from the teres major to the neck of the radius, with its major branches and the crossing of the median nerve

### Relations
The brachial artery is relatively superficial throughout its course. Its key anatomical relations change as it descends from the upper arm to the elbow.

| Aspect | Upper Part of Arm | Middle Part of Arm | Lower Part of Arm & Cubital Fossa |
| :--- | :--- | :--- | :--- |
| **Anterior** | Skin, superficial fascia, deep fascia, and medial cutaneous nerve of the forearm | Crossed by the median nerve from the lateral to the medial side | Bicipital aponeurosis (separates it from the [[median cubital vein]]) |
| **Posterior** | Triceps brachii muscle | [[Radial nerve]] and [[profunda brachii artery]] | Brachialis muscle |
| **Medial** | [[Ulnar nerve]] and [[basilic vein]] | Ulnar nerve | Median nerve |
| **Lateral** | Coracobrachialis muscle, biceps brachii muscle, and median nerve | Biceps brachii muscle | Tendon of the [[biceps brachii]] |

### Branches of the Brachial Artery
The brachial artery gives off several important branches to supply the arm and contribute to the collateral circulation of the elbow:
1.  **Profunda brachii artery**: The largest branch. It arises just below the teres major muscle, accompanies the radial nerve into the radial groove of the [[humerus]], and supplies the posterior compartment of the arm (e.g., [[triceps brachii]]).
2.  **Superior ulnar collateral artery**: Arises in the upper part of the arm, accompanies the ulnar nerve, and pierces the medial intermuscular septum to reach the posterior aspect of the medial epicondyle.
3.  **Inferior ulnar collateral artery** (Supratrochlear artery): Arises in the lower part of the arm and participates in the anastomoses around the elbow joint.
4.  **Nutrient artery to the humerus**: Enters the nutrient foramen of the humerus to supply the bone marrow.
5.  **Muscular branches**: Unnamed branches that supply the biceps brachii, [[coracobrachialis]], and [[brachialis]] muscles.
6.  **Terminal Branches**: The **radial artery** and **ulnar artery**.

### Anastomoses Around the Elbow Joint
To ensure continuous blood supply to the forearm when the elbow is flexed, an extensive arterial network links the brachial artery with the upper ends of the radial and ulnar arteries. 

*   **In front of the lateral epicondyle:** Anterior descending (radial collateral) branch of the profunda brachii artery anastomoses with the radial recurrent artery.
*   **Behind the lateral epicondyle:** Posterior descending (middle collateral) branch of the profunda brachii artery anastomoses with the interosseous recurrent artery.
*   **In front of the medial epicondyle:** Inferior ulnar collateral artery anastomoses with the anterior ulnar recurrent artery.
*   **Behind the medial epicondyle:** Superior ulnar collateral artery anastomoses with the posterior ulnar recurrent artery.

> [!warning] Diagram Alert
> flowchart or schematic drawing showing the arterial anastomoses around the elbow joint, differentiating the vessels in front of and behind the medial and lateral epicondyles of the humerus

### Surface Marking
The brachial artery can be marked on the surface of the arm by joining two specific points:
*   **Point 1:** At the lower limit of the lateral wall of the [[axilla]].
*   **Point 2:** In front of the elbow at the level of the neck of the radius, immediately medial to the palpable tendon of the biceps brachii.

### Clinical Anatomy
*   **Blood Pressure Measurement:** The brachial artery is the universal vessel used for recording blood pressure. The stethoscope is placed over the artery in the cubital fossa, just medial to the biceps tendon.
*   **Arterial Puncture:** Blood samples for blood gas analysis are commonly collected from the brachial artery.
*   **Volkmann's ischaemic contracture:** A supracondylar fracture of the humerus can displace bone fragments anteriorly, injuring or compressing the brachial artery. Occlusion of the artery leads to ischaemia of the deep flexor muscles of the forearm, resulting in a severe flexion deformity.
*   **Protection during Venipuncture:** The bicipital aponeurosis forms a strong fibrous shield that separates the superficial median cubital vein from the deep brachial artery. This protects the artery from accidental puncture during intravenous injections or blood donation.

### Mnemonic for Cubital Fossa Contents
To remember the arrangement of structures in the cubital fossa from medial to lateral, use the mnemonic **MBBR** (or "**M**y **B**rother **B**akes **R**olls"):
*   **M** = Median nerve
*   **B** = Brachial artery
*   **B** = Biceps brachii tendon
*   **R** = Radial nerve (on a deeper plane)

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
