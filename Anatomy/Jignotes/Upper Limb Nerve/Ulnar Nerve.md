---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 355
---

# Ulnar Nerve

### Root Value and Origin
The ulnar nerve is a major terminal branch of the medial cord of the brachial plexus. 
*   **Root Value:** Ventral rami of **C8 and T1**. 
*   *Note:* It frequently receives C7 fibers from the lateral root of the [[median nerve]] (which supply the [[flexor carpi ulnaris]]).

### Course and Relations
The ulnar nerve navigates through multiple regions of the upper limb, with distinct anatomical relationships in each:

*   **In the Axilla:** It lies between the [[axillary vein]] and [[axillary artery]] on a deeper plane.
*   **In the Arm:** It initially descends medial to the [[brachial artery]]. At the middle of the arm, it pierces the medial intermuscular septum to enter the posterior compartment. It then descends behind the medial epicondyle of the humerus (where it is easily palpable and colloquially referred to as the **funny bone**).
*   **In the Forearm:** It enters the anterior compartment of the forearm by passing between the two heads of the flexor carpi ulnaris (forming the cubital tunnel). It runs downwards along the lateral border of the flexor carpi ulnaris. In the lower two-thirds of the forearm, it lies medial to the ulnar artery.
*   **At the Wrist and Palm:** It passes *superficial* to the [[flexor retinaculum]] (covered by a superficial slip known as the volar carpal ligament) and enters the palm through [[Guyon's canal]]. Just distal to the pisiform bone, it terminates by dividing into superficial and deep branches.

> [!warning] Diagram Alert
> Course of the ulnar nerve from the axilla to the hand showing its relation to the medial epicondyle and Guyon's canal

### Branches and Distribution
Often referred to as the **musician's nerve** because it governs the fine, intricate movements of the fingers, it has no branches in the arm. Its branches in the forearm and hand are summarized below:

| Region | Branch Type | Specific Branches / Innervation |
| :--- | :--- | :--- |
| **Forearm** | **Muscular** | Supplies the flexor carpi ulnaris and the medial half of the [[flexor digitorum profundus]]. |
| **Forearm** | **Cutaneous** | **Palmar cutaneous branch**: Arises in the mid-forearm, supplies the skin over the medial one-third of the palm.<br>**Dorsal cutaneous branch**: Arises ~7.5 cm above the wrist, supplies the medial half of the dorsum of the hand and the proximal parts of the medial 2.5 digits. |
| **Forearm** | **Articular** | Branches to the [[elbow joint]]. |
| **Hand (Superficial Branch)** | **Muscular** | Supplies the [[palmaris brevis]] (a subcutaneous muscle). |
| **Hand (Superficial Branch)** | **Cutaneous** | Digital branches supplying the palmar skin of the medial 1.5 digits (little finger and medial half of the ring finger) and their nail beds. |
| **Hand (Deep Branch)** | **Muscular** | Supplies the hypothenar eminence muscles (Abductor, Flexor, and Opponens digiti minimi), medial two [[lumbricals]] (3rd and 4th), all 8 [[interossei]] (4 palmar, 4 dorsal), and the [[adductor pollicis]]. It may also supply the deep head of the [[flexor pollicis brevis]]. |
| **Hand (Deep Branch)** | **Articular** | Branches to the wrist joint and intercarpal, carpometacarpal, and intermetacarpal joints. |

> **Mnemonic for Deep Branch Motor Supply in Hand:** 
> **"A-F-O, I-L-A"** 
> **A**bductor, **F**lexor, **O**pponens digiti minimi (Hypothenar group)
> **I**nterossei (All 8)
> **L**umbricals (Medial 2)
> **A**dductor pollicis 

### Clinical Anatomy and Applied Aspects

#### 1. Ulnar Nerve Entrapment Syndromes
*   **Cubital Tunnel Syndrome**: Entrapment of the ulnar nerve between the two heads of the flexor carpi ulnaris at the elbow. Leads to paralysis of the medial half of the flexor digitorum profundus, all hypothenar muscles, interossei, and adductor pollicis. Presents with tingling and numbness along the medial border of the forearm and the medial 1.5 digits.
*   **Guyon's Canal Syndrome**: Entrapment at the wrist within Guyon's canal (between the [[pisiform]] and the hook of hamate). Spares the forearm muscles and the medial dorsum of the hand (since the dorsal cutaneous branch arises proximal to the wrist).

#### 2. Ulnar Claw Hand
A characteristic deformity caused by the paralysis of the interossei and medial lumbricals. 
*   **Mechanism:** The normal function of lumbricals and interossei is to flex the metacarpophalangeal (MCP) joints and extend the interphalangeal (IP) joints. Their paralysis leads to the unopposed action of the extensor digitorum (causing MCP hyperextension) and the long flexors (causing IP flexion). 
*   **Appearance:** Hyperextension at the MCP joints and flexion at the IP joints, most pronounced in the 4th and 5th digits (ring and little fingers).

#### 3. Ulnar Paradox
The severity of the ulnar claw hand depends on the level of the nerve lesion.
*   **High Lesion (at the elbow):** Produces a *less* pronounced claw hand. Why? Because the medial half of the flexor digitorum profundus is also paralyzed, reducing the flexion pull on the distal interphalangeal (DIP) joints of the 4th and 5th digits.
*   **Low Lesion (at the wrist):** Produces a *more* pronounced claw hand. Why? Because the flexor digitorum profundus remains intact and actively flexes the DIP joints against the paralyzed intrinsic hand muscles.
> **Mnemonic for Ulnar Paradox:** *"The closer to the paw, the worse the claw."*

> [!warning] Diagram Alert
> Comparison of a normal hand posture vs Ulnar Claw Hand showing MCP hyperextension and IP flexion of the ring and little fingers

### Clinical Tests for Ulnar Nerve Integrity
*   **Froment's Sign (Book Test):** Evaluates the adductor pollicis. The patient is asked to grasp a book or piece of paper between the thumb and index finger. In an ulnar nerve lesion, the adductor pollicis is paralyzed. To hold the paper, the patient unconsciously compensates by forcefully flexing the interphalangeal joint of the thumb using the [[flexor pollicis longus]] (supplied by the median nerve).
*   **Card Test (Palmar Interossei):** Evaluates the adduction power of the fingers. A card is placed between the patient's extended fingers, and the patient is asked to hold it tightly while the examiner tries to pull it away. 
*   **Egawa Test (Dorsal Interossei):** Evaluates the abduction power of the fingers. The patient places their hand flat on a table and is asked to actively abduct (spread) the middle finger side-to-side.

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
