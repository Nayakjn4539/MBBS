---
status: pending
tags: []
subject: Pharmacology
topic: Coagulation
up: 678
---

# Rutin

Information regarding rutin in the context of coagulation is not present in the provided sources. You may want to independently verify the following information, which is drawn from outside medical knowledge.

Rutin (also known as rutoside or vitamin P) is a naturally occurring bioflavonoid glycoside found in various plants, including buckwheat, citrus fruits, and apples. In the context of coagulation and the cardiovascular system, rutin is traditionally categorized as a capillary protectant and mild systemic hemostatic agent, though modern research also highlights its anti-thrombotic properties.

**Role in Hemostasis and Capillary Protection**
Historically, rutin and its semi-synthetic derivatives (such as oxerutins or troxerutin) have been used to manage conditions associated with microvascular bleeding.
*   **Decreased Capillary Fragility:** Rutin acts on the vascular endothelium to stabilize blood vessel walls, thereby reducing capillary permeability and fragility. It is frequently used to treat or prevent conditions characterized by spontaneous capillary bleeding, such as easy bruising, petechiae, epistaxis (nosebleeds), and small retinal hemorrhages. 
*   **Chronic Venous Insufficiency:** By strengthening the vascular walls and reducing the leakage of fluids into the interstitium, rutin derivatives are commonly prescribed for the symptomatic relief of chronic venous insufficiency, varicose veins, and hemorrhoids.

**Anticoagulant and Antithrombotic Properties**
While rutin is used therapeutically to prevent capillary oozing (a hemostatic function), it paradoxically exhibits anticoagulant and antithrombotic effects when looking at pathological clot formation:
*   **Inhibition of Protein Disulfide Isomerase (PDI):** Recent pharmacological research has identified rutin as a potent inhibitor of protein disulfide isomerase (PDI). PDI is an enzyme rapidly secreted from activated platelets and endothelial cells during vascular injury, and it is critical for thrombus formation. By inhibiting PDI, rutin effectively blocks both platelet accumulation and fibrin generation.
*   **Inhibition of Platelet Aggregation:** Rutin has been shown to inhibit platelet aggregation, interfering with primary hemostasis and making it a compound of interest for preventing arterial and venous thrombosis (such as deep vein thrombosis).

In summary, while rutin is classically utilized in medicine to treat capillary fragility and control microvascular bleeding, its specific biochemical mechanisms also include the inhibition of platelet aggregation and fibrin generation, giving it notable antithrombotic potential.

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
