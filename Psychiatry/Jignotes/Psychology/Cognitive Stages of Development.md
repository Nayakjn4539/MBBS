---
status: pending
tags: []
subject: Psychiatry
topic: Psychology
up: 241
---

# Cognitive Stages of Development

# Cognitive Stages of Development (Jean Piaget)

Jean Piaget (1896–1980) revolutionized the understanding of intellectual development, proposing that cognitive development is a continuous process of structural organization and reorganization. He argued that children are not passive recipients of information, but active constructors of their own knowledge through interactions with the world. 

## Core Concepts of Cognitive Development

Before diving into the stages, it is essential to understand the functional mechanisms that Piaget identified as driving intellectual growth. 

*   **Schema (Scheme):** The basic building block of intelligent behavior. It is the mental structure or organization of actions as they are generalized by repetition in similar circumstances. 
*   **Assimilation:** The process of taking new information and integrating it into already existing cognitive structures or schemas.
    *   *Mnemonic Note:* **A**ssimilation = **A**dd to existing.
*   **Accommodation:** The process of modifying existing cognitive structures to adapt to new, incoming environmental data that cannot be completely assimilated. 
    *   *Mnemonic Note:* A**cc**ommodation = **C**hange or **C**reate new.
*   **Equilibration:** The dynamic, self-regulating balance between assimilation and accommodation. It acts as the internal mechanism that compensates for external disturbances, driving the child toward higher levels of cognitive adaptation.

## Stages of Cognitive Development

*Mnemonic for the Order of Stages:* **S**mart **P**eople **C**ook **F**ish 
(**S**ensorimotor, **P**reoperational, **C**oncrete Operational, **F**ormal Operational)

| Stage | Age Range | Key Developmental Characteristics |
| --- | --- | --- |
| **Sensorimotor** | Birth to 1.5–2 years | • Sensory and motor exploration of the environment.<br>• Development of **Object Permanence**.<br>• Transition from inborn reflexes to active experimentation and insight. |
| **Preoperational** | 2 to 7 years | • Development of the **Semiotic (Symbolic) Function**.<br>• Use of deferred imitation, mental imagery, drawing, and language.<br>• Egocentric thought with limited introspection. |
| **Concrete Operational** | 7 to 11 years | • Mastery of **Conservation** (volume, weight, quantity).<br>• Ability to perform mental operations based on **Reversibility**.<br>• Skills in class inclusion (categorization) and seriation. |
| **Formal Operational** | 11 years and older | • Abstract and conceptual thinking.<br>• **Hypothetical-deductive** reasoning.<br>• Propositional thought and complex combinatorial systems. |

## Detailed Breakdown of the Stages

### I. Sensorimotor Stage (Birth to 2 years)
In this initial period, the infant's mental schemas depend entirely on physical perceptions and bodily movements, unassisted by internal thoughts or symbols. 

*   **Progression of Action:** The infant moves from primitive, uncoordinated inborn reflexes (e.g., sucking, palmar grasp) to discovering the environment through trial and error, and eventually to primitive insight. 
*   **Primary, Secondary, and Tertiary Circular Reactions:** The infant learns to repeat actions that produce pleasurable or interesting outcomes, first accidentally with their own body (primary), then with external objects (secondary), and finally through active, deliberate experimentation with multiple means to achieve a goal (tertiary).
*   **Object Permanence:** The most critical achievement of this stage is the knowledge that objects in the external world have an independent existence, even when they are entirely out of the child's sight. While a very young infant acts as if "out of sight means ceasing to exist", by 6 to 9 months, they will begin actively searching for dropped or hidden objects, demonstrating a mental representation of the item.

### II. Preoperational Stage (2 to 7 years)
This stage marks the shift from strictly physical actions to internal, representational thought. 

*   **The Semiotic (Symbolic) Function:** The child gains the ability to use a "signifier" (such as a word, drawing, or gesture) to represent a "signified" object or event. This dramatically liberates the child from the immediate constraints of space and time.
*   **Symbolic Play:** The child engages in "pretend" games, such as pretending a cardboard box is a pet cat or treating inanimate objects as if they possess human qualities. 
*   **Deferred Imitation:** The ability to observe a model's behavior and replicate it hours or days after the model has disappeared (e.g., putting on a parent's hat and mimicking their walk long after they have left the house).
*   **Egocentrism:** A hallmark of this stage is a unique, self-centered logic. The child views the world almost exclusively from their own perspective and struggles to understand that others may have different thoughts, feelings, or vantage points. 

### III. Concrete Operational Stage (7 to 11 years)
During this stage, cognitive structures become more organized and flexible. Thinking becomes logical, but it remains strictly tethered to physical, concrete objects and immediate realities.

*   **Mental Operations:** Actions become interiorized, reversible, and integrated into organized logical systems. 
*   **Conservation:** The logical certainty that an object's core properties (such as quantity, weight, and volume) remain invariant even when the object undergoes superficial perceptual transformations. For instance, realizing that pouring water from a short, wide glass into a tall, thin glass does not change the total amount of water.
*   **Reversibility:** The ability to mentally undo an action. This occurs via:
    *   *Inversion:* Understanding that adding liquid to a container (+A) can be reversed by pouring it out (-A).
    *   *Reciprocity:* Understanding that the increased height of the liquid in a new container is exactly offset by its narrower width.
*   **Class Inclusion:** The ability to think categorically by understanding superordinate and subordinate classes (e.g., recognizing that a group of 3 dogs and 2 cats contains more "pets" than "dogs").
*   **Seriation:** The ability to arrange objects dimensionally, such as ordering a set of rods from shortest to longest.

### IV. Formal Operational Stage (11 years and above)
The final stage extends throughout adolescence and into adulthood. Full adult intelligence develops as logical operations are emancipated from concrete reality and applied to abstract concepts.

*   **Hypothetical-Deductive Thought:** The adolescent reverses the concrete operational relationship between the real and the possible. They can invent abstract hypotheses, predict possible outcomes, and systematically test them against reality. 
*   **Propositional Thought:** The ability to manipulate abstract statements and logical propositions without needing empirical, concrete demonstrations. 
*   **Combinatorial Systems:** Instead of addressing variables randomly, the adolescent can isolate specific causal factors by systematically examining all possible combinations of variables while holding others constant.
*   **Adolescent Egocentrism:** The shift to formal operations is initially accompanied by a period where adolescents struggle to differentiate their own abstract thoughts from those of others. This leads to hypersensitivity, social anxiety, and the unrealistic presumption that others are constantly focusing on them and observing their flaws or ideals.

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
