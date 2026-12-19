---
status: pending
tags: []
subject: Physiology
topic: Blood Coagulation
up: 474
---

# Mechanisms maintining Fluidity of Blood

### Mechanisms Maintaining Fluidity of Blood

The fluidity of blood and the absence of [[thrombosis]] (intravascular clot) are vital physiological states essential for normal circulation and tissue perfusion. Under normal conditions, the blood remains fluid within the vascular compartment due to a delicate balance between procoagulant (clotting) and anticoagulant forces. When intact, several interdependent regulatory mechanisms ensure that blood does not spontaneously clot in undamaged vessels and that any physiological blood coagulation remains localized to the specific site of injury.

#### 1. Role of the Intact Endothelium
The vascular endothelium is the most critical barrier preventing spontaneous activation of the coagulation cascade. It maintains blood fluidity through several structural and biochemical properties:
*   **Endothelial Smoothness:** The smooth surface of the [[Mechanisms maintining Fluidity of Blood\|endothelial cells]] prevents the contact activation of the intrinsic clotting pathway (specifically preventing the activation of [[Coagulation Cascade)|Factor XII]]).
*   **Glycocalyx Layer:** The normal endothelium is coated with a glycocalyx, a mucopolysaccharide layer that strongly repels [[clotting factors]] and circulating [[platelets]].
*   **Thrombomodulin Expression:** The endothelial membrane expresses a specialized receptor called thrombomodulin. Thrombomodulin binds to any circulating [[Direct Thrombin Inhibitors\|thrombin]], preventing it from converting [[fibrinogen]] to fibrin. Furthermore, the thrombin-thrombomodulin complex activates [[Protein C]], creating a powerful anticoagulant feedback loop.
*   **Secretion of Prostacyclin and Nitric Oxide:** Intact endothelial cells continuously secrete [[prostacyclin]] ($PGI_2$) and [[nitric oxide]] (NO). Both of these factors are potent vasodilators and actively inhibit platelet adhesion and platelet aggregation on the vessel wall.

#### 2. Hemodynamic Factors
*   **Dynamism of Blood Flow:** The continuous and dynamic flow of blood physically prevents the local accumulation of activated clotting factors. If a small amount of thrombin or other factors are activated in the circulation, the rapidly moving blood washes them away, diluting their concentration in the [[Blood|blood plasma]] before they can successfully assemble into a solid hemostatic plug or thrombus.

#### 3. Natural Intravascular Anticoagulants
The body produces several endogenous anticoagulants that circulate in the blood plasma to neutralize trace amounts of activated clotting factors.
*   **Antithrombin III (AT-III):** This circulating alpha-globulin is a primary inhibitor of thrombin and other activated serine proteases in the coagulation cascade (such as Factors IXa, Xa, XIa, and XIIa). 
*   **[[Heparin]]:** A highly negatively charged conjugated polysaccharide naturally secreted in small amounts by mast cells and [[basophils]] in the pericapillary connective tissue. Heparin by itself has little anticoagulant power, but it acts as a powerful catalyst. It binds with Antithrombin III, enhancing its ability to inactivate thrombin and Factor Xa by 100- to 1000-fold.
*   **Protein C and [[Protein S]]:** These are Vitamin K-dependent factors. Once activated by the thrombin-thrombomodulin complex, Activated Protein C (APC) works with its cofactor, Protein S, to proteolytically degrade and inactivate Factor Va and Factor VIIIa, thus halting the amplification of the coagulation cascade.
*   **Tissue Factor Pathway Inhibitor (TFPI):** A polypeptide secreted predominantly by endothelial cells that specifically binds to and inhibits the Tissue Factor-Factor VIIa complex and Factor Xa, thereby blocking the early stages of the extrinsic coagulation pathway.

> [!warning] Diagram Alert
> A flowchart illustrating the interactions of the natural anticoagulants (Antithrombin III, Protein C, Protein S, and TFPI) inhibiting their specific target factors in the coagulation cascade

#### 4. The Fibrinolytic System
To prevent a newly formed clot from extending beyond the immediate site of vascular injury and occluding the entire vessel, the fibrinolytic system is concurrently activated.
*   **Mechanism of Fibrinolysis:** Plasminogen, an inactive plasma protein trapped within the clot, is converted to its active enzyme form, Fibrinolytics, by tissue plasminogen activator (t-PA).
*   **Function of Plasmin:** Plasmin is a powerful proteolytic enzyme that breaks down the fibrin mesh, fibrinogen, and other clotting factors, effectively dissolving the clot and checking its spread. This process generates fibrin degradation products (FDPs).

#### Summary of Natural Anticoagulants
| Anticoagulant | Primary Source | Mechanism of Action |
| :--- | :--- | :--- |
| **Prostacyclin ($PGI_2$) & Nitric Oxide** | Endothelial cells | Inhibits platelet aggregation and promotes vasodilation |
| **Thrombomodulin** | Endothelial cells | Binds thrombin; resulting complex activates Protein C |
| **Antithrombin III** | Liver | Inactivates thrombin and Factors IXa, Xa, XIa, XIIa |
| **Heparin** | Mast cells, Basophils | Significantly accelerates the action of Antithrombin III |
| **Protein C & Protein S** | Liver (Vitamin K dependent) | Inactivates Factors Va and VIIIa |
| **Tissue Factor Pathway Inhibitor** | Endothelial cells | Inhibits the Tissue Factor/VIIa complex |
| **Plasmin** | Converted from Plasminogen | Digests fibrin to prevent clot expansion |

> **Mnemonic for Key Intravascular Anticoagulants:**
> **H**ealthy **A**rteries **P**revent **C**lot **S**pread
> (**H**eparin, **A**ntithrombin III, **P**rotein **C**, Protein **S**)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
