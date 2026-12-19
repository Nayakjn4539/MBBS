---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 357
---

# Neutralization Tests

### Neutralization Test

**Definition and Principle**
A neutralization test is a specific type of antigen-antibody reaction in which the biological effects of a virus or a bacterial toxin are neutralized by homologous [[Antibody]]. 

*   **Purpose:** It is primarily used to detect the presence of a neutralizing antibody in a patient's serum, or to verify the identity of a specific microbial antigen or exotoxin.
*   **Mechanism:** The specific Antibody (such as an antitoxin or antiviral antibody) binds to the active site of the toxin or the surface receptor of a virus. This binding completely blocks the agent's ability to bind to host cells, cause hemolysis, or induce cytopathic effects.

> [!warning] Diagram Alert
> flowchart showing virus or toxin binding to a host cell versus virus or toxin blocked by neutralizing antibodies preventing cell entry or damage

**Classification of Neutralization Tests**

#### 1. Viral Neutralization Tests
These tests evaluate the ability of a patient serum to neutralize the infectivity of a specific virus.

*   **Viral Neutralization Assay:**
    *   The patient's serum is mixed with a live viral suspension and inoculated into a susceptible host system (such as a cell culture, embryonated egg, or live animal).
    *   *Positive result:* The virus fails to produce a cytopathic effect or disease, indicating the presence of specific neutralizing antibodies in the patient's serum.
*   **Hemagglutination Inhibition test (HAI):**
    *   Used for viruses that possess surface hemagglutinin antigens (e.g., [[Influenza virus]], [[Rubella virus]]).
    *   Normally, these viruses agglutinate red blood cells (RBCs). If the patient's serum contains specific antibodies, they bind directly to the viral hemagglutinin and *inhibit* hemagglutination.

#### 2. In Vitro Toxin Neutralization Tests
These tests are performed outside a living organism to visually observe the neutralization of bacterial toxins by specific antitoxins.

| **Test Name** | **Target Organism / Toxin** | **Mechanism / Observation** |
| :--- | :--- | :--- |
| **Nagler reaction** | [[Clostridium perfringens]] (alpha toxin / lecithinase) | Grown on egg yolk agar. One half of the plate is smeared with specific antitoxin. The alpha toxin causes opalescence on the side without antitoxin, but is neutralized (no opalescence) on the antitoxin side. |
| **Antistreptolysin O test (ASO)** | [[Streptococcus pyogenes]] (Streptolysin O) | Patient serum containing ASO antibodies neutralizes the hemolytic activity of Streptolysin O, preventing the lysis of added red blood cells. |
| **In vitro hemolysis inhibition test** | [[Clostridium tetani]] (Tetanolysin) | Tetanolysin normally produces hemolysis on blood agar, which is selectively inhibited by adding specific tetanus antitoxin. |

> [!warning] Diagram Alert
> illustration of an egg yolk agar plate showing the nagler reaction with opalescence on one half and clear agar on the antitoxin treated half

#### 3. In Vivo Toxin Neutralization Tests
These tests involve the use of live animal models or human skin to observe the neutralization of lethal or tissue-damaging toxins by protective Antibody.

*   **Schick test:**
    *   An intradermal test historically used to determine a person's susceptibility to [[diphtheria]].
    *   A small amount of diphtheria toxin is injected into the skin. If the person lacks neutralizing antibodies, a local inflammatory reaction occurs. If they have circulating antitoxin (immune), the toxin is neutralized, and no reaction occurs.
*   **Toxigenicity test for [[Microbiology/Jignotes/Cns/Tetanus|Tetanus]]:**
    *   Used to demonstrate tetanospasmin production by an isolated strain of Clostridium tetani.
    *   Culture extract is injected into the root of the tail of a test mouse.
    *   *Control:* Another mouse is pre-injected with tetanus antitoxin.
    *   *Result:* The test mouse develops ascending spastic paralysis and dies, while the control mouse survives due to toxin neutralization.
*   **Mouse bioassay for Botulism:**
    *   Used to detect [[botulinum toxin]] from food, stool, or serum specimens.
    *   Extract is injected into mice. Unprotected mice develop flaccid paralysis and die within 48 hours, while control mice protected by polyvalent botulinum antitoxin survive.

> **Mnemonic to remember classical examples of Neutralization Tests:**
> **"VANS"**
> *   **V** - **Viral neutralization test**
> *   **A** - **Antistreptolysin O test (ASO)**
> *   **N** - **Nagler reaction**
> *   **S** - **Schick test**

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
