---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 331
---

# Proximal Transverse Carpal Arch

### Arches of the Hand
The human hand is highly adapted for grasping and manipulating objects, a function vastly supported by its architectural arches. The static and dynamic configurations of the hand are organized into three distinct arches:
*   **Proximal transverse arch**: Formed by the two rows of carpal bones.
*   **Distal transverse arch**: Formed by the distal ends of the metacarpal bones.
*   **Longitudinal arch**: Runs along the length of the hand, anchored by the 2nd and 3rd metacarpal bones, which act as the fixed keystone for the palmar arches.

### Proximal Transverse Carpal Arch

#### Anatomical Formation
The proximal transverse carpal arch constitutes the foundational bony framework of the wrist. The anatomical arrangement of the carpal bones naturally creates a dorsal convexity and a deep palmar concavity. It is formed by eight carpal bones arranged in two rows:
*   **Proximal row**: [[Scaphoid]], [[Lunate]], [[Triquetral]], and [[Pisiform]].
*   **Distal row**: [[Trapezium]], [[Trapezoid]], [[Capitate]], and [[Hamate]].

> [!warning] Diagram Alert
> Transverse section through the carpal bones showing the dorsal convexity and palmar concavity forming the proximal transverse carpal arch and the boundaries of the carpal tunnel

#### Key Bony Landmarks (The Pillars)
The palmar concavity of the proximal transverse carpal arch is maintained and deepened by prominent bony projections on its medial and lateral margins. These act as the pillars of the arch:
*   **Lateral Pillar (Radial side)**: Formed by the tubercle of the scaphoid and the crest of the trapezium.
*   **Medial Pillar (Ulnar side)**: Formed by the pisiform bone and the hook of the hamate.

#### Associated Structures
*   **[[Flexor Retinaculum]]**: Also known as the transverse carpal ligament, this is a strong fibrous band that bridges the anterior concavity of the carpus. 
*   **[[Carpal Tunnel]]**: The flexor retinaculum effectively converts the palmar concavity of the proximal transverse carpal arch into a closed fibro-osseous tunnel known as the carpal tunnel. 

| Structure | Medial Attachments | Lateral Attachments |
| :--- | :--- | :--- |
| **Flexor Retinaculum** | Pisiform bone, Hook of the hamate | Tubercle of the scaphoid, Crest of the trapezium |

#### Functional Significance
*   **Mechanical Protection**: The arch safely houses and protects the vital structures traversing the wrist, notably the [[median nerve]] and the flexor tendons (tendons of the [[flexor digitorum superficialis]], [[flexor digitorum profundus]], and [[flexor pollicis longus]]).
*   **Mechanical Advantage**: Together with the flexor retinaculum, the arch acts as a functional pulley system for the flexor tendons, preventing bowstringing during active wrist and finger flexion.
*   **Cupping of the Palm**: The deep palmar concavity enables the hand to conform around objects, massively increasing grip strength and the ability to hold spherical or cylindrical objects.

#### Clinical Correlation
Any condition that reduces the volume of the space created by the proximal transverse carpal arch and the flexor retinaculum can compress the median nerve. This leads to **[[Carpal tunnel syndrome]]**, presenting as tingling, numbness, and sensory loss over the lateral 3½ digits, combined with weakness or atrophy of the muscles of the thenar eminence (producing an ape-like or monkey-like hand deformity).

#### Mnemonic for the Carpal Bones
To easily remember the bones forming the proximal transverse carpal arch (from lateral to medial, proximal row then distal row):
**"She Looks Too Pretty, Try To Catch Her"**
*   **S**he: Scaphoid
*   **L**ooks: Lunate
*   **T**oo: Triquetral
*   **P**retty: Pisiform
*   **T**ry: Trapezium
*   **T**o: Trapezoid
*   **C**atch: Capitate
*   **H**er: Hamate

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
