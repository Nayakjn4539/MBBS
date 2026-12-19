---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 748
---

# Plasma Protein Synthesis

### Plasma Protein Synthesis by the Liver

#### Overview of Hepatic Protein Production
The liver is the central organ responsible for synthesizing almost all of the proteins present in the [[Blood|blood plasma]], with the notable exception of [[immunoglobulins]] (which are produced by the immune system). This continuous synthetic activity is vital for maintaining fluid balance, [[hemostasis]], and the transport of various molecules throughout the body.

#### Major Classes of Plasma Proteins Synthesized

| Protein Class | Principal Functions | Key Examples |
| :--- | :--- | :--- |
| **[[Albumin]]** | Acts as the major determinant of plasma oncotic pressure; binds and transports [[Bilirubin Metabolism\|unconjugated bilirubin]], [[free fatty acids]], and certain drugs. | [[Albumin\|Serum albumin]] |
| **[[Clotting Factors]]** | Essential components of the blood coagulation cascade; required to prevent excessive bleeding. | [[Fibrinogen]], Prothrombin |
| **Acute-phase proteins** | Synthesized and rapidly secreted into the plasma in response to stressful stimuli, [[Hospital Infection Control\|infection]], or tissue injury. | [[C-Reactive Protein#C-Reactive Protein\|C-reactive protein]] |
| **Binding proteins** | Facilitate the transport of steroids and other [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]] throughout the aqueous bloodstream. | [[Thyroxine-binding globulin]], Cortisol-binding globulin |

#### Regulation and Regeneration
*   **Rapid Replacement:** Following an event like blood loss, the liver has a robust regenerative capacity and can replace the lost [[plasma proteins]] within a period of days to weeks.
*   **Hepatic Mitosis:** Severe plasma protein depletion triggers a strong compensatory mechanism, causing rapid mitosis of hepatic cells. This results in temporary physical growth of the liver, coupled with a massively accelerated output of plasma proteins until normal circulating concentrations are fully restored.

> [!warning] Diagram Alert
> Flowchart illustrating the liver's feedback response to plasma protein depletion, demonstrating the progression from blood loss/protein deficit to hepatocyte mitosis, accelerated protein synthesis, and restoration of homeostasis.

#### Clinical Significance & Applied Physiology
Because the liver is the absolute powerhouse for plasma protein synthesis, chronic or severe [[Chronic Liver Disease|liver disease]] profoundly compromises overall physiological Functional Organization Of The Human Body And Control Of Internal Environment. 

*   **Hypoalbuminemia:** In severe conditions like cirrhosis, the failing liver cannot synthesize adequate albumin, causing blood levels to fall precipitously. The resulting drop in plasma oncotic pressure leads to fluid extravasation out of capillaries, manifesting as generalized edema, peripheral edema, and massive fluid accumulation in the abdominal cavity known as [[ascites]].
*   **Bleeding Disorders:** The failure to synthesize sufficient clotting factors disrupts the coagulation cascade, rendering liver-disease patients highly susceptible to severe, difficult-to-control hemorrhages.

> **Mnemonic:** To remember the main groups of plasma proteins synthesized by the liver, think **A-B-C-A**:
> *   **A**lbumin
> *   **B**inding proteins (for steroids/hormones)
> *   **C**lotting factors
> *   **A**cute-phase proteins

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
