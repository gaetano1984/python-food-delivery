<?php

namespace App\Filament\Widgets;

use Filament\Widgets\StatsOverviewWidget;
use Filament\Widgets\StatsOverviewWidget\Stat;
use App\Models\Order;
use App\Models\Dish;

class DashboardOrders extends StatsOverviewWidget
{
    protected function getStats(): array
    {
        $oggi = [today('Europe/Rome')->utc(), today('Europe/Rome')->endOfDay()->utc()];
        return [
            //
            Stat::make(
                'Ordini di oggi', 
                $o = Order::whereBetween(
                    'created_at', 
                    $oggi
                )->count()
            ),
            Stat::make(
                'Incasso di oggi',
                function() use ($oggi){
                    
                    $o = Order::whereBetween(
                        'created_at', 
                        $oggi
                    )
                    ->whereIn('status', ['paid', 'delivered'])
                    ->get()->toArray();

                    $id_price = [];
                    foreach($o as $o_temp){
                        foreach($o_temp['order'] as $order){
                            if(!array_key_exists($order['price'], $id_price)){
                                $id_price[$order['price']]=0;
                            }
                            $id_price[$order['price']]+=$order['quantity'];
                        }
                    }

                    $price = Dish::whereIn('price_id', array_keys($id_price))
                        ->select('price', 'price_id')
                        ->get();

                    $tot=0;
                    foreach($price as $price_temp){
                        $tot += $id_price[$price_temp['price_id']] * $price_temp['price'];
                    }
                    return number_format($tot, 2, ',', '.')."€";
                }
            )
        ];
    }
}
