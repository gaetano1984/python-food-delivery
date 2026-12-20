<?php

namespace App\Console\Commands;

use Illuminate\Console\Attributes\Description;
use Illuminate\Console\Attributes\Signature;
use Illuminate\Console\Command;
use App\Models\User;

#[Signature('app:create-admin')]
#[Description('Creazione Admin')]
class CreateAdmin extends Command
{
    /**
     * Execute the console command.
     */
    public function handle()
    {
        //
        $check_pwd = false;

        $name = $this->ask('nome ');
        $cognome = $this->ask('cognome ');
        $email = $this->ask('email ');
        $password = $this->secret('password ');
        $check_password = $this->secret('confermare la password ');
        while($check_pwd==false){            
            if($password==$check_password){
                $check_pwd=true;
            }
            else{
                $password = $this->secret('password ');
                $check_password = $this->secret('confermare la password: ');
            }
        }

        if(User::where('email', $email)->exists()){
            $this->error('Esiste già questo admin');
            return Command::FAILURE;
        }
        
        $user = new User();
        $user->email = $email;
        $user->name = $name;
        $user->lastname = $cognome;
        $user->role = 'admin';
        $user->password = $password;
        $user->save();

        return Command::SUCCESS;
    }
}
