---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 842
---

# Popliteal Artery

### Beginning, Course, and Termination
*   The Popliteal artery is the direct continuation of the [[Femoral artery]].
*   It begins at the opening in the adductor magnus muscle (hiatus magnus), which is located at the junction of the middle and lower one-third of the thigh.
*   It runs downwards and slightly laterally to reach the lower border of the popliteus muscle.
*   It terminates at the distal border of the popliteus by dividing into its two terminal branches: the [[Anterior tibial artery]] and the [[Posterior tibial artery]].

### Relations in the Popliteal Fossa
The popliteal artery is the deepest structure within the popliteal fossa. 

| Relation | Associated Structures |
| :--- | :--- |
| **Anterior (Deep)** | Popliteal surface of the femur, back of the knee joint capsule, and the fascia covering the popliteus muscle. |
| **Posterior (Superficial)** | Fat, the [[Tibial nerve]], and the popliteal vein. *Note: The popliteal vein lies between the nerve and the artery, and is adherent to the artery.* |
| **Lateral** | Biceps femoris and lateral condyle of the femur (in the upper part); plantaris and lateral head of gastrocnemius (in the lower part). |
| **Medial** | Semimembranosus and medial condyle of the femur (in the upper part); tibial nerve, popliteal vein, and medial head of gastrocnemius (in the lower part). |

> [!warning] Diagram Alert
> boundaries and contents of the popliteal fossa highlighting the deepest position of the popliteal artery

### Branches
The popliteal artery gives off several branches that supply the surrounding musculature and the knee joint:

1. **Muscular Branches**
   *   *Upper Muscular Branches (2 or 3):* Supply the adductor magnus and hamstring muscles, terminating by anastomosing with the fourth perforating artery.
   *   *Lower Muscular Branches (Sural Arteries):* Supply the muscles of the calf, such as the gastrocnemius and plantaris.

2. **Genicular (Articular) Branches**
   Five distinct genicular branches supply the knee joint and participate in the intricate arterial network called the anastomoses around the knee joint. 
   *   *Superior Medial Genicular Artery*.
   *   *Superior Lateral Genicular Artery*.
   *   *Middle Genicular Artery:* Pierces the oblique popliteal ligament to supply the cruciate ligaments and synovial membrane.
   *   *Inferior Medial Genicular Artery*.
   *   *Inferior Lateral Genicular Artery*.

### Clinical Anatomy
*   **Popliteal Pulse:** It is difficult to feel because the artery lies very deep within the popliteal fossa. To detect the pulse, deep palpation is required just medial to the midline of the fossa. This artery is also utilized for auscultating while measuring blood pressure in the lower limb.
*   **Vulnerability to Injury:** The artery is relatively tethered at the adductor hiatus proximally, and by the fascia related to the soleus distally. Because of this fixation, it is highly susceptible to damage during knee injuries, such as dislocations or distal femoral fractures. 
*   **Aneurysm and Thrombosis:** Aneurysms of the popliteal artery are not uncommon. In young subjects, a fibrous band fixing the artery above the femoral condyles can cause continuous traction, sometimes leading to primary thrombosis.
*   **Atherosclerosis:** If the popliteal artery is affected by atherosclerosis, the lower part of the artery usually remains patent, making it a viable site for vascular grafts.

### Easy Mnemonic for Popliteal Fossa Contents
To remember the arrangement of the main structures (Artery, Vein, Nerve) in the popliteal fossa from medial to lateral:
*   **Upper Part (Medial to Lateral):** **A**nne **V**isits **N**ed (**A**rtery, **V**ein, **N**erve).
*   **Lower Part (Medial to Lateral):** **N**ed **V**isits **A**nne (**N**erve, **V**ein, **A**rtery).
*(And from posterior to anterior/superficial to deep in the middle, it's also **N**erve, **V**ein, **A**rtery!)*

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
