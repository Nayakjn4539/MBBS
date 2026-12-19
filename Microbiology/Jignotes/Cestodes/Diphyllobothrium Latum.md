---
status: pending
tags: []
subject: Microbiology
topic: Cestodes
up: 295
---

# Diphyllobothrium Latum

Also known as the **fish tapeworm** or **human broad tapeworm**, Diphyllobothrium latum is the largest cestode (tapeworm) that parasitizes the human intestine. 

#### Morphology
*   **Adult Worm**: It is the longest tapeworm infecting humans, measuring up to 10 meters or more in length. The body can contain over 3,000 segments and consists of three main parts:
    *   **Scolex (Head)**: Spoon-shaped and features two longitudinal grooves called **bothria** (one on the ventral surface and one on the dorsal surface) which are used for attachment to the [[intestinal mucosa]]. *Importantly, it lacks suckers and an armed rostellum*.
    *   **Neck**: An unsegmented, elongating region situated immediately behind the scolex. It serves as the growing end where new segments arise.
    *   **Strobila (Body)**: Consists of segments known as **proglottids**. The mature segments are characteristically broader than they are long (hence the name *latum*).
*   **Eggs**: They are oval, **operculated** (possess a lid-like structure), and are unembryonated when passed in human feces. They are **non-bile stained** (colorless in a saline mount).
*   **Larval Stages**: The parasite passes through distinct larval stages: **coracidium**, **procercoid larva**, and **plerocercoid larva** (also known as sparganum).

> [!warning] Diagram Alert
> Schematic representation of the scolex of Diphyllobothrium latum showing bothria, and its operculated egg

#### Life Cycle
Diphyllobothrium latum requires **three hosts** to complete its complex life cycle.
*   **[[Life cycle of Parasites|Definitive Host]]**: Man (and occasionally other fish-eating mammals like dogs and cats).
*   **First Intermediate Host**: Freshwater copepods, specifically **Cyclops**.
*   **Second Intermediate Host**: **Freshwater fish** (e.g., salmon, trout, pike).
*   **Infective Form**: **Plerocercoid larva** present in the flesh of infected fish.
*   **Mode of Transmission**: Humans acquire the infection by ingesting raw or undercooked freshwater fish harboring the infective plerocercoid larva.

> [!warning] Diagram Alert
> Life cycle of Diphyllobothrium latum showing transmission from human feces to water, uptake by Cyclops, ingestion by fish, and final consumption by humans

#### Pathogenesis and Clinical Features
*   **Asymptomatic Infection**: The majority of infections remain asymptomatic and are only incidentally diagnosed.
*   **Diphyllobothriasis**: Symptomatic cases may present with mild gastrointestinal disturbances such as abdominal discomfort, [[Epidemiology & control of acute diarrheal disease|diarrhea]], vomiting, indigestion, and weight loss.
*   **[[Megaloblastic Anemia]]**: The most unique and severe complication. The adult worm competitively absorbs massive amounts of **[[Vitamin B12]]** in the small intestine, starving the host of this essential nutrient. This leads to clinical manifestations identical to [[pernicious anemia]], along with possible neurological manifestations due to the deficiency.

#### Laboratory Diagnosis
*   **Stool Microscopy**: The definitive diagnosis is established by the detection of the characteristic **operculated, non-bile stained eggs** or expelled proglottids in the patient's feces.
*   **Blood Picture (Hematology)**:
    *   Presence of **macrocytes** (enlarged RBCs).
    *   Increased Mean Corpuscular Volume (**MCV** > 95 fl).
    *   Increased Mean Corpuscular Hemoglobin (**[[Demography And Family Planning\|MCH]]**).
    *   Normal Mean Corpuscular Hemoglobin Concentration (**MCHC** = 32–36 g/dL).

#### Treatment and Prevention

| Management Strategy | Details |
| :--- | :--- |
| **Primary Drug of Choice** | **[[Praziquantel]]** (administered as a single dose of 5–10 mg/kg) |
| **Alternative Drug** | **[[Niclosamide]]** |
| **Supportive Therapy** | Parenteral **Vitamin B12** supplementation is essential if the patient manifests megaloblastic anemia. |
| **Prevention** | Ensure proper cooking of fish (at least 10 minutes at 50°C) or deep freezing raw fish (-10°C for 24 hours) prior to consumption. |

*Mnemonic to remember key features of Diphyllobothrium latum:*
**D. LATUM**
*   **D**eficiency of Vitamin B12
*   **L**argest/Longest tapeworm
*   **A**nemia (Megaloblastic anemia)
*   **T**hree hosts (Man, Cyclops, Fish)
*   **U**ndercooked fish causes it
*   **M**arine/freshwater cycle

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
