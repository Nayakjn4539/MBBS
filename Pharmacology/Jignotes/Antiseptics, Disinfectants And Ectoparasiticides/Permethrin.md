---
status: pending
tags: []
subject: Pharmacology
topic: Antiseptics, Disinfectants And Ectoparasiticides
up: 1363
---

# Permethrin

**Permethrin** is a potent, broad-spectrum pyrethroid insecticide that serves as the first-choice drug for the treatment of [[scabies]] and [[pediculosis]] (lice infestation).

#### Mechanism of Action
*   **Target:** Insect nervous system.
*   **Action:** It causes neurological paralysis in the insects.
*   **Mechanism:** The paralysis is likely achieved by delaying depolarization of the nerve cell membranes.

> [!warning] Diagram Alert
> mechanism of action of permethrin on insect nerve cell depolarization

#### Clinical Efficacy and Safety Profile
*   **Cure Rates:** Achieves nearly 100% cure rates for both scabies and pediculosis.
*   **Comparative Efficacy:** Proven to be more effective than [[lindane]], [[benzyl benzoate]], and [[crotamiton]]. It is highly effective even in cases that are nonresponsive to lindane.
*   **Resistance:** Resistance to permethrin is considered very rare.
*   **Toxicity:** Human toxicity is exceptionally low—estimated to be 40 to 400 times lower than that of lindane.
*   **Pharmacokinetics:** Systemic absorption through the skin is minimal, and the drug persists on the skin for days after application.

#### Clinical Uses & Application Guidelines

A single application is generally sufficient for most cases. The application method depends on the condition being treated:

| Indication | Formulation Used | Application Method | Wash-off Time |
| :--- | :--- | :--- | :--- |
| **Scabies** | 5% cream or 5% lotion | Apply all over the body, except the face and head. | Wash off after 8–12 hours. |
| **Pediculosis** (Head lice) | 1% cream rinse, 1% lotion, or 5% lotion | Massage approximately 30 g into the scalp. | Wash off after 10 minutes. |

#### Adverse Effects
Side effects are generally localized, mild, and transient. 

***Mnemonic to remember Permethrin side effects: BITER***
*   **B** – Burning sensation
*   **I** – Itching
*   **T** – Tingling
*   **E** – Erythema
*   **R** – Rash

#### Common Trade Names
*   **For Scabies:** PERMITE, OMITE, NOMITE (5% cream); SCABERID (5% cream, 1% soap); SCABPER (5% lotion).
*   **For Pediculosis:** PERLICE, KERALICE (1% cream rinse); ELICE (5% lotion); SCALTIX (1% lotion).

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
