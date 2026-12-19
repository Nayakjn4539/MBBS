---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 310
---

# Trichuris trichiura

### Trichuris trichiura (Whipworm)

#### Introduction and Classification
Trichuris trichiura, commonly known as the **whipworm**, is an important **intestinal nematode** that infects humans. It belongs to the class **Adenophorea**, superfamily **Trichinelloidea**, and family **Trichuridae**. The infection caused by this parasite is known as **[[Trichuriasis]]**.

#### Morphology
**Trichuris trichiura** exists in distinct morphological forms: the adult worm and the egg.

**1. Adult Worm**
*   **Shape:** The adult worm resembles the handle of a whip, hence the name **whipworm**. The anterior 3/5th of the body is thin and hair-like, while the posterior 2/5th is thick and stout.
*   **Male Worm:** Measures 30–45 mm in length. Its posterior end is coiled.
*   **Female Worm:** Longer than the male, measuring 35–50 mm. Its posterior end is shaped like a comma or an arc.

**2. Egg**
*   **Shape:** Characteristic **barrel-shaped egg** (or lemon-shaped) with prominent **mucus plugs** at both poles.
*   **Size:** Measures 50–54 µm in length and 22–23 µm in width.
*   **Color:** It is a **bile-stained egg**, appearing yellowish-brown in a saline mount.
*   **Stage:** It is passed in the feces in an **unembryonated state**.
*   **Property:** The egg floats in a **saturated salt solution**.

> [!warning] Diagram Alert
> Drawing showing the whip-like morphology of the adult male and female Trichuris trichiura worms, alongside a microscopic view of its characteristic barrel-shaped egg with bipolar mucus plugs

#### Habitat
The adult worms primarily reside in the **large intestine**, specifically the **cecum** of humans.

#### Life Cycle
*   **Host:** Completes its life cycle in a single host (**Man**). There is no intermediate host.
*   **Infective Stage:** **Embryonated eggs** containing the first-stage larva (L1 larva).
*   **Mode of Transmission:** Infection is acquired through the **feco-oral route** by ingestion of food and water contaminated with embryonated eggs.

**Stages of Development:**
1.  **Ingestion:** Humans ingest the infective **embryonated eggs**.
2.  **Hatching:** The eggs hatch in the small intestine, releasing the larvae.
3.  **Maturation & Migration:** The larvae mature and eventually migrate to their primary habitat in the **large intestine** (cecum), where they grow into adult worms.
4.  **Egg Laying:** The adult female produces eggs (approximately 200 eggs/gram of feces per worm pair), which are excreted in the feces to continue the cycle.

#### Pathogenesis and Clinical Features
Most infections with **Trichuris trichiura** are asymptomatic. However, heavy worm burdens can lead to symptomatic disease due to mechanical irritation and blood loss.

| **Clinical Manifestation** | **Description** |
| :--- | :--- |
| **Chronic dysentery** | Frequent passage of loose stools with blood and mucus. |
| **Iron-deficiency anemia** | Caused by chronic mucosal bleeding and blood consumption by the worms. |
| **[[Rectal prolapse]]** | A classic complication in children with heavy, prolonged infection and severe straining during defecation. |

#### Laboratory Diagnosis
The diagnosis of **trichuriasis** relies on the demonstration of the parasite or its eggs in clinical specimens.

*   **[[Viral Gastroenteritis#Stool Examination|Stool examination]] (Microscopy):** 
    *   Demonstration of the characteristic **barrel-shaped eggs** with **mucus plugs** at both poles in the feces.
    *   Since egg output is high, a single direct wet mount is usually sufficient for symptomatic cases.
    *   **Concentration techniques** (like flotation in saturated salt solution) can be used to increase sensitivity in light infections.
*   **[[Proctoscopy]] / Colonoscopy:** Occasionally, the 3–5 cm whip-shaped adult worms can be directly visualized attached to the rectal or colonic mucosa.
*   **Other Findings:**
    *   **Peripheral blood eosinophilia** (usually < 15%).
    *   Increased serum **IgE levels**.

*(Mnemonic for eggs that float in saturated salt solution: **T E N S A** - **T**richuris, **E**nterobius, **N**ecator/Ancylostoma, **S**trongyloides (larvae rarely float), **A**scaris (fertilized)*

#### Treatment
The treatment for **Trichuris trichiura** infection involves anti-helminthic medications:
*   **[[Mebendazole]]**: 500 mg given as a single dose (Moderately effective, cure rate 70-90%).
*   **[[Albendazole]]**: 400 mg daily for three consecutive days.
*   **[[Ivermectin]]**: 200 mg/kg daily for three days.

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
