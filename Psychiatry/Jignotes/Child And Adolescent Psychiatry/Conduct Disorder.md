---
status: pending
tags: []
subject: Psychiatry
topic: Child And Adolescent Psychiatry
up: 208
---

# Conduct Disorder

# Conduct Disorder (CD)

## Definition & Core Concept
Conduct Disorder (CD) is a repetitive and persistent pattern of behavior in which the basic rights of others or major age-appropriate societal norms and rules are violated. It is more severe than ordinary childish mischief or adolescent rebelliousness and often leads to significant functional impairment in social, academic, or occupational settings.

## Diagnostic Criteria (DSM-5)
To diagnose CD, the patient must display at least **3 out of 15 criteria** in the past **12 months**, with at least **1 criterion present in the past 6 months**. If the patient is 18 years or older, they must *not* meet the criteria for Antisocial Personality Disorder (ASPD).

*Mnemonic for the 4 Categories of Conduct Disorder:* **TRAD** (Violating **T**heft/deceit, **R**ules, **A**ggression, **D**estruction)

### 1. Aggression to People and Animals
* Often bullies, threatens, or intimidates others.
* Often initiates physical fights.
* Has used a weapon that can cause serious physical harm (e.g., bat, brick, knife, gun).
* Has been physically cruel to people.
* Has been physically cruel to animals.
* Has stolen while confronting a victim (e.g., mugging, armed robbery, extortion).
* Has forced someone into sexual activity.

### 2. Destruction of Property
* Deliberate fire-setting with the intention of causing serious damage.
* Deliberate destruction of others' property (other than fire-setting).

### 3. Deceitfulness or Theft
* Has broken into someone else’s house, building, or car.
* Often lies to obtain goods/favors or avoid obligations (i.e., "conning" others).
* Has stolen items of nontrivial value without confronting the victim (e.g., shoplifting, forgery).

### 4. Serious Violations of Rules
* Often stays out at night despite parental prohibitions, beginning *before age 13*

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
