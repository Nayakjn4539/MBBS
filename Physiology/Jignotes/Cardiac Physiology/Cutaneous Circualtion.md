---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 217
---

# Cutaneous Circualtion

### GENERAL OVERVIEW OF CUTANEOUS CIRCULATION
The cutaneous circulation refers to the blood flow to the skin. While the metabolic demands of the skin are relatively low, its circulation is highly specialized and dynamic, primarily serving to maintain total body Functional Organization Of The Human Body And Control Of Internal Environment through temperature regulation and blood volume redistribution. 

*   **Normal Blood Flow:** At rest, blood flow to the skin is approximately **3.6 mL/100 gm/min** (roughly 400-500 mL/min, accounting for ~8-9% of total [[cardiac output]]).
*   **Variability:** During severe heat stress, cutaneous blood flow can increase enormously to dissipate heat.

### ANATOMICAL SPECIALIZATIONS OF SKIN VASCULATURE
The skin possesses unique vascular structures to fulfill its thermoregulatory and capacitance roles.

*   **Arteriovenous (AV) anastomoses:** 
    *   These are short, direct vascular channels connecting arterioles directly to venules, bypassing the capillary bed.
    *   **Locations:** Found predominantly in the **apical skin regions** (e.g., ear lobes, fingers, toes, palms of hands, and soles of feet).
    *   **Structure:** They possess thick muscular walls and lack true capillaries. 
    *   **Innervation:** They are heavily innervated by sympathetic vasoconstrictor fibers. 
*   **Hairpin-shaped Capillaries:** The terminal arterioles transition into metarterioles and then into hairpin-shaped capillary loops that project into the dermal papillae, which provide nutrition to the [[epidermis]].

> [!warning] Diagram Alert
> Flowchart showing the parallel pathways of blood flow in the skin, differentiating the capillary loops in dermal papillae from the deeper Arteriovenous (AV) anastomoses bypassing the capillaries

### MAJOR FUNCTIONS OF CUTANEOUS CIRCULATION
*   **Temperature Regulation (Thermoregulation):** Acts as a radiator. Vasodilation allows heat dissipation via radiation and convection, while vasoconstriction conserves core body heat in cold environments.
*   **Blood Reservoir (Capacitance Function):** The highly compliant cutaneous venous plexus holds a significant volume of blood. During stress states (e.g., hemorrhagic shock or [[hypovolemic shock]]), profound sympathetic vasoconstriction shifts blood from the skin to vital organs (like the brain and [[heart]]), maintaining central blood volume and [[venous return]].
*   **Nutrition:** Delivers oxygen and nutrients to the skin structures and supports Vitamin D3 synthesis (converting 7-dehydrocholesterol via sunlight exposure).

*Mnemonic for Cutaneous Circulation Functions: **TRN***
*   **T**hermoregulation
*   **R**eservoir (Blood)
*   **N**utrition & Vitamin Synthesis

### REGULATION OF CUTANEOUS BLOOD FLOW
Unlike many other regional circulations (like the brain or heart) which are predominantly controlled by local metabolic factors, the cutaneous circulation is primarily under **neural control**.

#### 1. Neural Control (Dominant)
*   **Sympathetic Vasoconstrictor System:** The primary controller of skin blood flow. Increased sympathetic tone releases [[norepinephrine]], causing intense vasoconstriction (especially at the AV anastomoses). Decreased sympathetic tone leads to passive vasodilation.
*   **Sympathetic Active Vasodilator System:** Involved in active vasodilation during heat stress, closely linked to the activation of sweat glands (often mediated by [[acetylcholine]] and co-transmitters like [[vasoactive intestinal peptide]] or [[bradykinin]] formed during sweating).

#### 2. Local Control (Minor)
*   **Direct Temperature Effects:** Direct application of cold causes local vasoconstriction, while local heat causes vasodilation.
*   **Cold-induced vasodilation (Lewis-Hunting response):** Prolonged exposure to severe cold initially causes extreme vasoconstriction, followed by cyclical episodes of vasodilation to prevent ischemic tissue damage.

---

### VASCULAR RESPONSES TO INJURY IN THE SKIN
The skin's blood vessels respond to mechanical trauma in highly specific, stereotyped patterns.

#### 1. The [[White Reaction]]
*   **Stimulus:** Drawing a pointed object *lightly* across the skin.
*   **Response:** Appearance of pale stroke lines within ~15 seconds.
*   **Mechanism:** Direct mechanical stimulation causes the contraction of precapillary sphincters, emptying blood out of the local capillaries and small veins.

#### 2. The Triple Response of Lewis
*   **Stimulus:** Drawing a pointed object *firmly* across the skin.
*   **Components:** Elicits three distinct sequential vascular responses (Red, Wheal, Flare).

| Component | Time of Onset | Characteristics | Mechanism |
| :--- | :--- | :--- | :--- |
| **1. Red Reaction** | ~10 seconds | A red line appears exactly along the stroke path. | Direct response of capillaries to mechanical pressure causing localized **capillary dilation**. |
| **2. Wheal** | Minutes | Localized swelling/edema along the red line. | Increased permeability of postcapillary venules leading to fluid extravasation. |
| **3. Flare** | Minutes | Diffuse, mottled reddening spreading outward from the injury site. | **Arteriolar dilation** mediated by an [[axon reflex]]. |

#### The Axon Reflex Mechanism
The flare component of the [[triple response]] represents a unique physiological phenomenon where a reflex arc occurs entirely within the peripheral branches of a sensory nerve, without involving the [[central nervous system]].
*   **Pathway:** Mechanical injury stimulates local sensory nerve endings (specifically Sensation Of Pain, Itch And Temperature). 
*   **Antidromic Conduction:** Action potentials travel up the sensory nerve fiber but then travel backward (**antidromically**) down other terminal branches of the same nerve fiber that supply nearby arterioles.
*   **Mediators:** The sensory nerve terminals release potent vasodilatory neuropeptides, primarily **Substance P** (which also contributes to the wheal by increasing vascular permeability) and **Calcitonin gene-related peptide** (CGRP).

> [!warning] Diagram Alert
> Schematic diagram showing the Axon Reflex: A noxious stimulus at the skin activating a sensory C-fiber, the impulse traveling centrally, then bifurcating antidromically down an adjacent collateral branch to release Substance P and CGRP onto a nearby arteriole, causing vasodilation (Flare).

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
