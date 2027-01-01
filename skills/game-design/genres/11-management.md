# Management, city building and business simulation

Give players a system they can explain, change and watch respond. Deliver a stock-and-flow map, time step, capacity and cost table, diagnostic view and a recovery test. In a city builder the player manages place and public trade-offs. In a shop simulation they might manage queues, quality and staff time. The same causal discipline applies.

## Make a patient decision visible

1. Begin with one service chain from demand to completion. Mark arrival rate, service time, workers, travel, storage and unmet demand. State whether excess waits, leaves, spoils or redirects.
2. Separate stocks such as inventory and cash from rates such as deliveries per hour. Define clock speed and update order. Decide whether a delivery can be consumed in the same tick. Test pause, accelerated time, save and resume.
3. Show a leading indicator, current bottleneck and result. A crowded queue, a worker walking too far and an ingredient shortage need distinct cues. Let the player inspect **why** a building is idle, where capacity is being consumed and when an investment will take effect.
4. Return a payoff to the world. After a successful investment the player should see a shorter line, a changed district or a new option. A ledger increase alone may obscure the connection between space and performance.

## Worked bottleneck

A ferry counter gets 18 customers per in-game hour. Two clerks each serve 7 per hour. The dock accepts 16 per hour. Maximum steady throughput is min(18,14,16) = 14 per hour. If everyone waits and capacity is unlimited, the waiting pool grows by four per hour. Adding a third clerk takes desk capacity to 21, but final throughput reaches only 16. The remaining two accumulate at the dock. If ticket margin is 3 coins and the clerk costs 7 coins per hour, the immediate gain of two completed fares adds 6 before the 7 cost, a net loss of 1 per hour. Improving both steps, changing arrival scheduling or valuing shorter waits may justify a different decision.

The arithmetic ignores random arrival bursts, walking and finite queues. Test a peak hour and the quiet period after it. Average capacity equal to average demand can still generate long waits. Track high waits and customers who left before service. A displayed average only for successful customers hides failures.

## Progression, return and business

Introduce one lag at a time. Give the player time to observe an effect before adding a second shock. Later combine a seasonal surge, a maintenance choice and two constituencies with different priorities. Avoid invisible taxes or a sudden collapse with no recoverable decision. Test debt, selling a key building, zero workers, blocked roads, depleted resources and loading while a delivery is in transit. Offer an emergency reversible option whose cost is clear.

Support return with an annotated ledger, remembered camera and last decision, plus alternative scenarios or sandbox constraints. Premium suits deep simulations and expansions. F2P needs an enjoyable baseline clock and clear value independent of waiting. Do not sell the only escape from an intentionally insolvent starting state.

## Make a queue observable over time

Start the ferry counter empty. For the first three hours assume demand stays at 18 per hour and the two-clerk desk can serve 14. With no abandonment, no other restrictions and departure capacity above desk output, 12 customers are waiting at the desk at the end of hour three. Now arrivals fall to ten an hour. The desk can reduce that queue by four each hour. It takes another three hours to clear even though demand has fallen. An impatient player who hires a clerk at hour four may attribute a normal recovery to the purchase.

Change to three clerks while 12 people are still waiting and ten more arrive during the next hour. The desks could process 21 of those 22, leaving one at the desk. The dock can accept only 16, so another five wait downstream if waiting space is available. Six people are still in the system. An upgrade panel displaying only the shorter desk queue would exaggerate the improvement. Track arrivals, customers waiting at each stage, completed trips and departures before service. Reconcile the total after every simulated hour. State whether arrivals and service can overlap within each period.

### Give players a decision before the result

Provide an hourly estimate and a visible timeline for the next sailing, payroll, weather and staffing change. Let the player compare adding a clerk, rescheduling departures, moving staff between shifts and increasing the next dock allocation. Make the cost, effective date and expected bottleneck clear. If approval takes two hours, the peak may be over before an investment becomes available. Test a forecast that differs from reality and explain how to adjust it.

Use one service quality rule that competes with immediate margin. For example, a customer who waits through two departures can choose another route. Show when that condition begins and how the player can respond. A higher-throughput arrangement might worsen the experience for one remote neighborhood. Compare total throughput, longest observed wait, lost demand, cash after expenses and distribution across destinations. The point is a readable trade, not a single correct build hidden in a spreadsheet.

### Preserve the operator's memory

On return, highlight the last investment, where it took effect, changes since the previous visit and the next consequential decision. Test a save during a shift change, a canceled purchase and a queue split between two facilities. Let a premium challenge start with a congested but recoverable district. For F2P, show exact optional benefits and keep the core operating clock and emergency corrections usable without purchase. Count sessions that end after a successful plan separately from exits immediately following an unexplained loss. A satisfying pause after stabilizing the ferry may predict a healthy return.

Test a price change while a customer is already in line and preserve the disclosed fare under the agreed rules.

## Working references

Use [economy design](../references/06-economy-design.md), [UI art](../../game-art/references/09-ui-art.md) and [return goals](../references/11-retention-and-long-term-engagement.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).
