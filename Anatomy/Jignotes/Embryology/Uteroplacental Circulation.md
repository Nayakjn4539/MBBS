---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 185
---

# Uteroplacental Circulation

### Overview of Uteroplacental Circulation

The uteroplacental circulation is the system of blood flow between the mother and the developing fetus, established within the [[placenta]]. It involves two entirely distinct but closely interacting circulatory systems: the maternal circulation supplying the intervillous space and the fetal circulation passing through the chorionic villi. The mother and fetus do not exchange blood directly; instead, nutrients, gases, and waste products diffuse across the placental barrier. 

> [!warning] Diagram Alert
> schematic representation showing maternal spiral arteries emptying into the intervillous space and fetal capillaries within the chorionic villi

### Development of the Circulation

The establishment of the uteroplacental circulation occurs in progressive stages, transforming the hostile uterine environment into a highly vascularized nutritive bed.

*   **Lacunar Stage:** Around the 9th day of pregnancy, small cavities called lacunae appear within the rapidly proliferating syncytiotrophoblast.
*   **Erosion of Maternal Sinusoids:** The invasive syncytiotrophoblast burrows deeper into the endometrium, eroding maternal capillaries which dilate to form maternal sinusoids. 
*   **Trophoblastic Plugging:** In early pregnancy, endovascular extravillous trophoblast cells invade the maternal spiral arteries and form plugs, restricting true blood flow. This creates a low-oxygen environment that protects the early embryo from oxygen free radical damage.
*   **Opening of Circulation:** By the end of the first trimester (weeks 10–14), these plugs degenerate, and maternal blood begins to flow continuously and freely into the intervillous space.

### Maternal Component: The Uteroplacental Flow

The maternal side of the circulation is designed to deliver a high volume of blood at low pressure to optimize exchange.

1.  **Arterial Supply:** Oxygenated maternal blood is delivered by the maternal spiral arteries located in the decidua basalis. 
2.  **Vascular Remodeling:** A critical event for a successful pregnancy is the physiological conversion of these narrow, musculoelastic spiral arteries into large-bore, low-resistance uteroplacental vessels by invading cytotrophoblast cells. 
3.  **The Intervillous Space:** Blood enters the intervillous space under maternal arterial pressure, driving it deep toward the chorionic plate. This space functions as a massive, shared blood pool bathing the branching chorionic villi.
4.  **Venous Drainage:** After exchange occurs, the deoxygenated maternal blood flows back through the intervillous space and exits via wide endometrial veins.

*   **Hemodynamic metrics:** In a fully formed placenta, the intervillous space contains about 150 mL of blood, which is completely replaced 3 to 4 times per minute (every 15–20 seconds). The total maternal blood flow through the intervillous space reaches approximately 500 mL/minute.

### Fetal Component: The Fetoplacental Flow

The fetal circulation within the placenta is entirely enclosed within capillary networks. 

1.  **Arterial Supply (Deoxygenated):** Deoxygenated blood, laden with waste products, is pumped from the fetal heart to the placenta via two umbilical arteries.
2.  **Capillary Exchange:** These arteries branch extensively within the chorionic plate and enter the stem villi, ultimately forming a dense capillary network within the tertiary chorionic villi. 
3.  **Venous Return (Oxygenated):** Freshly oxygenated, nutrient-rich blood is collected from the villous capillaries into venules, which merge to form a single, large umbilical vein that travels back to the fetus. 
4.  **Hemodynamic metrics:** The volume of fetal blood flowing through the fetal villi is approximately 400 mL/minute.

> **Mnemonic:** Remember the vessels in the umbilical cord with the word **AVA**. 
> **A**rtery - **V**ein - **A**rtery. 
> There are **2 Umbilical Arteries** (carrying deoxygenated blood *Away* from the fetal heart) and **1 Umbilical Vein** (carrying oxygenated blood to the fetal heart).

### The Placental Barrier (Maternal-Fetal Barrier)

Because humans have a hemochorial placenta, maternal blood directly contacts fetal chorionic tissue. However, the maternal and fetal blood streams do not mix. They are separated by the placental barrier.

#### Layers of the Barrier
The thickness and efficiency of the barrier change as pregnancy advances to accommodate the increasing metabolic demands of the fetus.

| Structure | Early Pregnancy Barrier | Late Pregnancy Barrier |
| :--- | :--- | :--- |
| **Outermost Layer** (Contacts maternal blood) | Thick syncytiotrophoblast | Severely thinned syncytiotrophoblast |
| **Middle Cellular Layer** | Continuous cytotrophoblast layer & its basal lamina | cytotrophoblast mostly disappears |
| **Connective Tissue** | Ample extraembryonic mesoderm | Edematous, highly reduced stroma |
| **Innermost Layer** (Contains fetal blood) | Fetal capillary endothelium & basement membrane | Fetal capillary endothelium tightly pressed against syncytiotrophoblast |

*Note: The thinning of the barrier in late pregnancy drastically increases the efficiency of gaseous and nutrient exchange.*

> [!warning] Diagram Alert
> cross-section of a tertiary chorionic villus comparing the layers of the placental barrier in early versus late pregnancy

### Clinical & Pathological Correlations

*   **Pre-eclampsia & Fetal Growth Restriction:** Failure of the extravillous trophoblast to properly invade and remodel the maternal spiral arteries into low-resistance vessels leads to placental ischemia, hypertension (pre-eclampsia), and poor fetal growth. 
*   **Placenta Previa:** Abnormal implantation of the blastocyst in the lower uterine segment, causing the placenta to partially or completely cover the internal cervical os. This can lead to severe maternal bleeding.
*   **Morbidly Adherent Placenta:** Characterized by abnormal depth of trophoblastic invasion into the uterine wall. Classified by depth: Placenta accreta (adhering directly to myometrium), Placenta increta (invading deep into myometrium), and Placenta percreta (penetrating through the uterine serosa). 
*   **Single Umbilical Artery:** Absence of one umbilical artery occurs in about 1% of pregnancies and is highly associated with other fetal congenital anomalies.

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
