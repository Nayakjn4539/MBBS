---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 843
---

# Popliteal Vein

### Formation, Course, and Termination
*   **Formation:** The popliteal vein is a major deep vein of the lower limb. It is formed at the distal border of the popliteus muscle by the union of the venae comitantes of the anterior and posterior tibial arteries.
*   **Course:** It ascends through the [[Popliteal Fossa]], acting as the primary venous drainage pathway for the leg. It is closely accompanied by the popliteal artery and the [[Tibial nerve]].
*   **Termination:** It terminates at the adductor hiatus (the opening in the adductor magnus muscle) at the junction of the middle and lower one-third of the thigh, where it continues upward as the [[Femoral vein]].

### Relations in the Popliteal Fossa
The relationship of the popliteal vein to the popliteal artery and tibial nerve changes as it ascends through the popliteal fossa. The popliteal artery is always the deepest (most anterior) structure, lying directly against the joint capsule and femur, while the vein is generally located posterior to the artery. 

| Part of Popliteal Fossa | Medial-to-Lateral / Superficial-to-Deep Arrangement | Structural Order |
| :--- | :--- | :--- |
| **Upper Part** | From *Medial to Lateral* | Popliteal Artery $\rightarrow$ Popliteal Vein $\rightarrow$ Tibial Nerve |
| **Middle Part** | From *Behind to Forwards* (Superficial to Deep) | Tibial Nerve $\rightarrow$ Popliteal Vein $\rightarrow$ Popliteal Artery |
| **Lower Part** | From *Medial to Lateral* | Tibial Nerve $\rightarrow$ Popliteal Vein $\rightarrow$ Popliteal Artery |

*(Note: The vein lies lateral to the artery in the proximal/upper part of the fossa and crosses to its medial side in the distal/lower part).*

### Tributaries
The popliteal vein receives multiple tributaries as it ascends:
1.  **Small saphenous vein**: Begins on the lateral side of the dorsum of the foot, ascends behind the lateral malleolus, and pierces the deep fascia in the lower part of the popliteal fossa to drain directly into the popliteal vein.
2.  **Veins corresponding to branches of the popliteal artery**: These include the muscular veins (draining the gastrocnemius, soleus, and hamstrings) and the genicular veins (draining the knee joint). 

### Clinical Anatomy
*   **Deep Vein Thrombosis (DVT):** Prolonged immobility (such as during long-distance air travel) can lead to blood pooling and thrombosis in the soleal venous sinuses of the calf. Since the soleus muscle acts as the "peripheral heart," lack of contraction allows clots to form, which can propagate superiorly into the popliteal vein and further into the femoral system. 
*   **Popliteal Pulse Palpation & Vascular Compression:** Because the popliteal vein lies superficial (posterior) to the popliteal artery, any expansion of the artery (such as a popliteal aneurysm) or a mass in the popliteal fossa (like a Baker's cyst) can compress the thin-walled popliteal vein, leading to compromised venous return and edema in the lower leg.
*   **Venous Duplication:** In some individuals, the popliteal vein may be duplicated, with the popliteal artery passing between the two veins (which are often bridged by communicating channels).

> [!warning] Diagram Alert
> Cross-section and posterior view of the Popliteal Fossa showing the changing relationship between the popliteal artery, popliteal vein, and tibial nerve at the upper, middle, and lower levels

### Mnemonics
To easily remember the relationship of structures in the popliteal fossa:
*   **Upper part** (Medial to Lateral): **AVN** (**A**rtery, **V**ein, **N**erve)
*   **Middle part** (Superficial to Deep): **NVA** (**N**erve, **V**ein, **A**rtery)
*   **Lower part** (Medial to Lateral): **NVA** (**N**erve, **V**ein, **A**rtery)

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
