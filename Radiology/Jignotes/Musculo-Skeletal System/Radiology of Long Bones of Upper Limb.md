---
status: pending
tags: []
subject: Radiology
topic: Musculo-Skeletal System
up: 171
---
# Radiology of Long Bones of Upper Limb

The long bones of the upper limb (humerus, radius, and ulna) are subject to a variety of traumatic, developmental, and pathological conditions. Radiographic evaluation of these structures requires a systematic approach to identify subtle fractures, joint dislocations, and classical deformities. 

### I. The Humerus (Arm)

The humerus is a tube-like structure that articulates proximally with the glenoid fossa of the scapula and distally with the radius and ulna. 

**1. Proximal Humeral Fractures**
*   **Mechanism & Demographics:** Frequently occur in elderly, osteopenic patients following a fall on an outstretched hand.
*   **Classification:** Evaluated using the *Neer Classification*, which is based on the number of fracture fragments and the degree of displacement.
*   **Associated Complications:** Highly associated with anterior and posterior glenohumeral joint dislocations. The most common early complication is **axillary nerve injury** (specifically the circumflex branch). Avascular necrosis is the worst prognostic outcome, especially in 4-part fractures.

**2. Humeral Shaft Fractures**
*   **Characteristics:** Usually spiral or oblique fractures resulting from significant direct impact. 
*   **Holstein-Lewis Fracture:** A specific fracture of the distal third of the humeral shaft extending into the radial groove. It carries a high risk of **radial nerve injury**, which clinically presents as wrist drop.

**3. Distal Humeral Fractures**
Distal fractures are categorized into three major intra- and extra-articular patterns:

| Fracture Type | Articular Involvement | Radiographic & Clinical Features |
| :--- | :--- | :--- |
| **Supracondylar** | Extra-articular | Transverse fracture line above the condyles. <br> • *Most common* elbow fracture in children. <br> • Typically an extension-type injury (distal fragment displaced posteriorly). <br> • Can injure the anterior interosseous nerve and brachial artery, risking Volkmann's ischemia. <br> • Malunion results in *Gunstock deformity*. |
| **Transcondylar** | Intra-articular | Fracture line passes through the condyles, causing separation of either the lateral or medial condyle. |
| **Intercondylar** | Intra-articular | A severe injury that completely separates the two condyles from each other and the humeral shaft. |

---

### II. The Radius and Ulna (Forearm)

The forearm functions mechanically as a closed ring. A fracture in one bone with significant shortening or angulation is almost always accompanied by a dislocation of the adjacent joint. 

**1. Proximal Forearm and Elbow Injuries**
*   **Radial Head Fracture:** The most common elbow injury in adults. Often, the fracture line is entirely occult on standard views. The diagnosis relies on indirect signs of joint effusion, specifically the **Positive Fat Pad Sign**. Normal elbows show a small anterior fat pad and no posterior fat pad. An intra-articular fracture causes hemarthrosis, which displaces the fat pads anteriorly and posteriorly.
*   **Olecranon Fracture:** Usually an intra-articular fracture resulting from a direct fall on a flexed elbow. The proximal bony fragment is characteristically displaced proximally due to the strong un-opposed pull of the triceps muscle.

**2. Forearm Shaft Fracture-Dislocations**
Because the forearm acts as a ring, simultaneous fractures and dislocations are classic. 

*   **Monteggia Fracture-Dislocation:** Fracture of the proximal ulna with an associated dislocation of the radial head at the elbow. Also known as a "night-stick injury" because it classically occurs when raising the arm to block a downward blow.
*   **Galeazzi Fracture-Dislocation (Reverse Monteggia):** Fracture of the distal radius (usually at the junction of the middle and distal third) with dislocation of the distal radio-ulnar joint at the wrist. 

*Mnemonic: The Italian Brawl!*
Imagine a student protest in Italy. A student named **Ulna Monteggia** tries to protect himself from a blow and suffers a fractured ulna and dislocated radial head. He trips the policeman, **Radii Galeazzi**, who falls on his outstretched hand, fracturing his radius and dislocating his distal radio-ulnar joint. 
Alternatively, remember **MURG**: **M**onteggia = **U**lna fracture, **R**adial head dislocation; **G**aleazzi = Radius fracture.

**3. Distal Radius and Wrist Fractures**
The distal forearm is one of the most frequently fractured sites in the human body. Recognizing the direction of displacement and articular involvement is crucial.

| Eponymous Fracture | Characteristics & Displacement | Classical Deformity / Sign |
| :--- | :--- | :--- |
| **Colles' Fracture** | Extra-articular fracture of the distal radius with **dorsal** displacement and palmar angulation of the distal fragment. Often impacts the proximal radius causing bone shortening. 50% associated with ulnar styloid fracture. | *Dinner Fork Deformity* visible on the lateral radiographic view. |
| **Smith's Fracture** | Extra-articular fracture of the distal radius with **volar (anterior)** displacement of the distal fragment. Essentially a reversed Colles' fracture. | Reverse dinner fork or garden spade deformity. |
| **Barton's Fracture** | Intra-articular fracture involving the posterior (dorsal) rim of the distal radius. | Displaced fragment takes the carpus with it. |
| **Reverse Barton's** | Intra-articular fracture involving the anterior (volar) rim of the distal radius. | Volar subluxation of the carpus. |
| **Chauffeur's Fracture** | Isolated fracture of the radial styloid. | Also known as a Hutchinson's fracture. |

---

### III. Developmental Deformities of the Forearm

**Madelung Deformity**
This is a congenital or secondary growth disturbance characterized by defective development of the inner (ulnar) third of the distal radial epiphysis. 
*   **Radiographic Findings:** The distal radius is abnormally short and bowed, causing an increased radiocarpal angle. The ulna is relatively long and dorsally subluxed. The proximal carpal row assumes a distinctive "V-shape" or wedge configuration, herniating proximally between the deformed radius and ulna.
*   **Clinical Picture:** Most common in adolescent females (often bilateral). It produces a visible bayonet-like appearance of the wrist on the lateral projection. 
*   **Associations:** The primary congenital form is frequently tethered by an abnormal fibrous band called *Vicker's ligament*, which connects the distal radius to the lunate. It may also be seen as part of dyschondrosteosis.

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
